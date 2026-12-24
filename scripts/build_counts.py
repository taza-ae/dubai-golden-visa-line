"""Build the published counts from Dubai Land Department transaction files.

Input : one or more DLD `transactions_*.csv.gz` (or .csv) files from the Dubai Pulse / data.dubai portal.
Output: data/sales_by_price_quarter.csv (quarter, segment, price band of AED 10,000, sales)
        data/sales_at_round_prices.csv  (sales at exactly each AED 100,000 step, before and after the rule)
        data/sales_at_exactly_2m.csv    (sales at exactly AED 2,000,000, by quarter)
        data/cleaning_log.csv          (how many rows each step kept or dropped, by segment)

Only counts leave this script. No row, building, project or area is written.
Usage : python scripts/build_counts.py path/to/transactions_*.csv.gz
"""
import csv, gzip, sys, os, collections

LOW, HIGH, STEP = 400_000, 6_000_000, 10_000      # price range and band width written out
FIRST_MONTH = "2016-01"
PERIODS = {"before": ("2018-Q1", "2021-Q4"), "after": ("2022-Q4", "2026-Q4")}
STEPS = range(600_000, 5_000_001, 100_000)         # round prices whose exact counts the tests need

def quarter(month):
    return month[:4] + "-Q" + str((int(month[5:7]) - 1) // 3 + 1)

SEGMENTS = {                                       # DLD procedure name -> segment
    "Sell": "ready",                               # sale of a finished home with a title deed
    "Sell - Pre registration": "offplan",          # sale of a home not yet finished (off-plan contract)
    "Delayed Sell": "ready_delayed",               # title registered at handover for a sale agreed earlier
}

def is_home(r):
    t, s, u = r["property_type_en"], r["property_sub_type_en"], r["property_usage_en"]
    if t == "Unit" and s in ("Flat", "Stacked Townhouses"):
        return True
    return t == "Villa" and u == "Residential"

def project_key(r):
    # DLD project number; else the building name; else (villas outside a registered project) the DLD area
    if r["project_number"]:
        return "P:" + r["project_number"]
    if r["building_name_en"]:
        return "B:" + r["building_name_en"]
    return "A:" + r["area_id"]

def open_any(p):
    return gzip.open(p, "rt", encoding="utf-8-sig") if p.endswith(".gz") else open(p, encoding="utf-8-sig")

def main(paths, outdir, keep_multi=False):
    log = collections.Counter()
    seen = set()
    rows = []
    for p in paths:
        for r in csv.DictReader(open_any(p)):
            if r["trans_group_en"] != "Sales":
                continue
            log["sales rows in file"] += 1
            seg = SEGMENTS.get(r["procedure_name_en"])
            if seg is None:
                log["other sale procedures (development, lease-to-own, payment plan...)"] += 1
                continue
            if not is_home(r):
                log["not a home (land, offices, shops, hotel rooms, hotel flats...)"] += 1
                continue
            month = r["instance_date"][:7]
            if month < FIRST_MONTH:
                log["before " + FIRST_MONTH] += 1
                continue
            try:
                worth = float(r["actual_worth"])
            except ValueError:
                worth = 0.0
            if worth <= 0:
                log["no price"] += 1
                continue
            # 1. same sale written twice: every field equal except the transaction id
            key = (r["instance_date"][:10], r["procedure_name_en"], r["area_id"], r["project_number"],
                   r["building_name_en"], r["procedure_area"], r["rooms_en"], r["property_sub_type_en"], r["actual_worth"])
            if key in seen:
                log[seg + ": repeated row dropped"] += 1
                continue
            seen.add(key)
            rows.append((seg, month, r["instance_date"][:10], r["procedure_name_en"],
                         project_key(r), worth))
    # 2. one price shared by several different homes on one day in one project: a multi-home deal whose
    #    registered value is not the price of one home. All rows of such a group are dropped.
    grp = collections.Counter((s, d, pr, pj, w) for s, m, d, pr, pj, w in rows)
    counts = collections.Counter()
    exact = collections.Counter({(p, s, b): 0 for p in PERIODS for s in ("ready", "offplan") for b in STEPS})
    exact_2m = collections.Counter()
    for s, m, d, pr, pj, w in rows:
        if grp[(s, d, pr, pj, w)] > 1 and not keep_multi:
            log[s + ": multi-home deal dropped"] += 1
            continue
        log[s + ": kept"] += 1
        if LOW <= w < HIGH:
            b = int(w // STEP) * STEP
            q = quarter(m)
            counts[(q, s, b)] += 1
            if b == 2_000_000:
                exact_2m[(q, s)] += w == b
            for p, (first, last) in PERIODS.items():
                if w == b and first <= q <= last and (p, s, b) in exact:
                    exact[(p, s, b)] += 1
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "sales_by_price_quarter.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quarter", "segment", "band_from_aed", "band_to_aed", "sales"])
        for (q, s, b) in sorted(counts):
            w.writerow([q, s, b, b + STEP, counts[(q, s, b)]])
    with open(os.path.join(outdir, "sales_at_round_prices.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["period", "segment", "price_aed", "sales"])
        for (p, s, b) in sorted(exact, key=lambda k: (list(PERIODS).index(k[0]), k[1], k[2])):
            w.writerow([p, s, b, exact[(p, s, b)]])
    with open(os.path.join(outdir, "sales_at_exactly_2m.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quarter", "segment", "sales"])
        for (q, s) in sorted(exact_2m):
            w.writerow([q, s, exact_2m[(q, s)]])
    with open(os.path.join(outdir, "cleaning_log.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["step", "rows"])
        for k, v in log.items():
            w.writerow([k, v])
    for k, v in log.items():
        print(f"{v:>9}  {k}")

if __name__ == "__main__":
    args = sys.argv[1:]
    keep = "--keep-multi-home-deals" in args          # sensitivity run: skip cleaning step 2
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    if "--out" in args:
        out = args[args.index("--out") + 1]
        args = [a for a in args if a not in ("--out", out)]
    args = [a for a in args if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    main(args, out, keep)
