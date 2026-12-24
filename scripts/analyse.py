"""Every result in this repo, computed from the counts in data/ only (no DLD file needed).

Writes results/*.csv and results/results.json. Usage: python scripts/analyse.py
Pure Python 3.8+, no packages. Random draws use a fixed seed, so results repeat exactly.
"""
import csv, json, math, os, random, statistics, collections, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = dict(zip(sys.argv[1::2], sys.argv[2::2]))     # optional: --data DIR --out DIR --before 2018-Q1:2021-Q4 --merge-delayed 1
DATA = ARGS.get("--data", os.path.join(HERE, "..", "data"))
OUT = ARGS.get("--out", os.path.join(HERE, "..", "results"))
STEP = 10_000
LINE = 2_000_000

# Periods, in quarters. AFTER starts in the quarter whose first month is the one the AED 2M property route for the 10-year visa took effect (see METHOD.md).
PERIODS = {
    "before": ("2018-Q1", "2021-Q4"),
    "between": ("2022-Q1", "2022-Q3"),
    "after": ("2022-Q4", "2026-Q4"),
}
if "--before" in ARGS:
    PERIODS["before"] = tuple(ARGS["--before"].split(":"))
BANDS = [0.01, 0.025, 0.05, 0.10]                      # half-width of the band on each side, share of the price step
PLACEBOS = [x * 100_000 for x in range(6, 51) if x != 20]   # every other AED 100,000 step from 600k to 5M
SEGS = ["ready", "offplan", "ready_delayed"]
BOOT = 200
random.seed(20221003)

# ---------- load ----------
H = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))   # H[seg][quarter][band] = sales
def kind(r):
    return "ready" if ARGS.get("--merge-delayed") == "1" and r["segment"] == "ready_delayed" else r["segment"]
for r in csv.DictReader(open(os.path.join(DATA, "sales_by_price_quarter.csv"))):
    H[kind(r)][r["quarter"]][int(r["band_from_aed"])] += int(r["sales"])
# sales at exactly a round price: at every AED 100,000 step for the two main periods, at AED 2M for every quarter
EXACT_STEP = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))   # [seg][period][price]
for r in csv.DictReader(open(os.path.join(DATA, "sales_at_round_prices.csv"))):
    EXACT_STEP[r["segment"]][r["period"]][int(r["price_aed"])] += int(r["sales"])
EXACT_2M = collections.Counter()                                                             # [seg, quarter]
for r in csv.DictReader(open(os.path.join(DATA, "sales_at_exactly_2m.csv"))):
    EXACT_2M[(kind(r), r["quarter"])] += int(r["sales"])

def span(a, b):
    return lambda m: a <= m <= b

def hist(seg, keep):
    c = collections.Counter()
    for m, h in H[seg].items():
        if keep(m):
            c.update(h)
    return c

def nb(L, w):                       # band half-width in AED 10k steps, at least one step
    return max(1, round(L * w / STEP))

def above_below(h, L, w):
    k = nb(L, w)
    a = sum(h[L + i * STEP] for i in range(k))
    b = sum(h[L - (i + 1) * STEP] for i in range(k))
    return a, b

# ---------- 1. ratios and placebo ranks ----------
def ratio_change(h0, h1, L, w):
    a0, b0 = above_below(h0, L, w)
    a1, b1 = above_below(h1, L, w)
    if min(a0, b0, a1, b1) < 10:
        return None
    d = math.log(a1 / b1) - math.log(a0 / b0)
    se = math.sqrt(1 / a0 + 1 / b0 + 1 / a1 + 1 / b1)
    return dict(above_before=a0, below_before=b0, above_after=a1, below_after=b1,
                ratio_before=a0 / b0, ratio_after=a1 / b1, change=math.exp(d) - 1,
                change_lo=math.exp(d - 1.96 * se) - 1, change_hi=math.exp(d + 1.96 * se) - 1, logd=d)

ratio_rows, placebo_rows = [], []
SEGS = [s for s in SEGS if s in H]
P = {s: {p: hist(s, span(*PERIODS[p])) for p in PERIODS} for s in SEGS}
for s in SEGS:
    for w in BANDS:
        main = ratio_change(P[s]["before"], P[s]["after"], LINE, w)
        pl = {L: ratio_change(P[s]["before"], P[s]["after"], L, w) for L in PLACEBOS}
        pl = {L: v for L, v in pl.items() if v}
        far = {L: v for L, v in pl.items() if abs(L - LINE) >= 2 * nb(LINE, w) * STEP}   # bands do not touch 2M's
        def rank(d):
            return sum(1 for v in d.values() if v["logd"] >= main["logd"])
        ratio_rows.append(dict(segment=s, band_pct=w * 100, band_aed=nb(LINE, w) * STEP, **{k: v for k, v in main.items() if k != "logd"},
                               placebos=len(pl), placebos_as_high=rank(pl), placebos_far=len(far), placebos_far_as_high=rank(far),
                               perm_p=(rank(far) + 1) / (len(far) + 1),
                               placebo_median_change=math.exp(statistics.median(v["logd"] for v in far.values())) - 1))
        for L, v in sorted(pl.items()):
            placebo_rows.append(dict(segment=s, band_pct=w * 100, step_aed=L, ratio_before=v["ratio_before"],
                                     ratio_after=v["ratio_after"], change=v["change"]))

# ---------- 1b. same, leaving out sales at exactly the step price (is it only the round-number heap?) ----------
PX = EXACT_STEP
noexact_rows = []
# the round-price counts exist for the main periods and kinds of sale only, so a changed run leaves this check out
for s in ([] if "--before" in ARGS or "--merge-delayed" in ARGS else ["ready", "offplan"]):
    w = 0.05
    def chg(L):
        h0 = P[s]["before"].copy(); h0[L] -= PX[s]["before"][L]
        h1 = P[s]["after"].copy(); h1[L] -= PX[s]["after"][L]
        return ratio_change(h0, h1, L, w)
    main = chg(LINE)
    far = {L: chg(L) for L in PLACEBOS if abs(L - LINE) >= 2 * nb(LINE, w) * STEP}
    far = {L: v for L, v in far.items() if v}
    ex0 = PX[s]["before"][LINE] / max(1, above_below(P[s]["before"], LINE, w)[0])
    ex1 = PX[s]["after"][LINE] / max(1, above_below(P[s]["after"], LINE, w)[0])
    noexact_rows.append(dict(segment=s, band_pct=5, ratio_before=main["ratio_before"], ratio_after=main["ratio_after"],
                             change=main["change"], change_lo=main["change_lo"], change_hi=main["change_hi"],
                             placebos_far=len(far), placebos_far_as_high=sum(1 for v in far.values() if v["logd"] >= main["logd"]),
                             share_of_above_at_exactly_2m_before=ex0, share_of_above_at_exactly_2m_after=ex1))

# ---------- 2. bunching estimate (smooth curve with round-price effects, area around the step left out) ----------
def solve(A, y):                    # least squares by normal equations, Gaussian elimination
    n = len(A[0])
    M = [[sum(A[r][i] * A[r][j] for r in range(len(A))) for j in range(n)] + [sum(A[r][i] * y[r] for r in range(len(A)))] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        if abs(M[c][c]) < 1e-12:
            continue
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
    return [M[i][n] / M[i][i] if abs(M[i][i]) > 1e-12 else 0.0 for i in range(n)]

def design(L, deg, span):
    lo, hi = int(L * (1 - span) // STEP) * STEP, int(L * (1 + span) // STEP) * STEP
    bands = list(range(lo, hi, STEP))
    rows = []
    for b in bands:
        x = (b + STEP / 2 - L) / (L * span)
        r = [x ** k for k in range(deg + 1)]
        r += [1.0 if b % 500_000 == 0 else 0.0,                       # round-price effects: sales heap at
              1.0 if b % 100_000 == 0 else 0.0,                       # 500k, 100k and 50k steps
              1.0 if b % 50_000 == 0 else 0.0]
        rows.append(r)
    return bands, rows

def bunch(h, L, z=0.05, deg=5, span=0.4, boot=BOOT):
    bands, A = design(L, deg, span)
    k = nb(L, z)
    out = set(range(L - k * STEP, L + k * STEP, STEP))
    def fit(cnt):
        idx = [i for i, b in enumerate(bands) if b not in out]
        beta = solve([A[i] for i in idx], [cnt[i] for i in idx])
        cf = [sum(a * c for a, c in zip(A[i], beta)) for i in range(len(bands))]
        up = [i for i, b in enumerate(bands) if L <= b < L + k * STEP]
        dn = [i for i, b in enumerate(bands) if L - k * STEP <= b < L]
        ea = sum(cnt[i] - cf[i] for i in up); ca = sum(cf[i] for i in up)
        eb = sum(cnt[i] - cf[i] for i in dn); cb = sum(cf[i] for i in dn)
        return ea / ca if ca > 0 else float("nan"), eb / cb if cb > 0 else float("nan"), ea, eb
    cnt = [h[b] for b in bands]
    if sum(cnt) < 200:
        return None
    est = fit(cnt)
    draws = []
    for _ in range(boot):
        draws.append(fit([poisson(c) for c in cnt]))
    def ci(j):
        v = sorted(d[j] for d in draws)
        if not v:
            return float("nan"), float("nan")
        return v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]
    return dict(excess_above=est[0], excess_above_lo=ci(0)[0], excess_above_hi=ci(0)[1],
                excess_below=est[1], excess_below_lo=ci(1)[0], excess_below_hi=ci(1)[1],
                extra_sales_above=est[2], extra_sales_below=est[3], n_window=sum(cnt), draws=[d[0] for d in draws])

def poisson(lam):
    if lam <= 0:
        return 0
    if lam > 60:
        return max(0, round(random.gauss(lam, math.sqrt(lam))))
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= random.random()
        if p <= L:
            return k
        k += 1

bunch_rows, bunch_placebo = [], []
for s in ["ready", "offplan"]:
    for z in (0.025, 0.05, 0.10):
        for deg in (3, 5, 7):
            r0 = bunch(P[s]["before"], LINE, z, deg)
            r1 = bunch(P[s]["after"], LINE, z, deg)
            d = [b - a for a, b in zip(r0["draws"], r1["draws"])]
            ds = sorted(d)
            bunch_rows.append(dict(segment=s, window_pct=z * 100, degree=deg,
                                   **{k + "_before": v for k, v in r0.items() if k != "draws"},
                                   **{k + "_after": v for k, v in r1.items() if k != "draws"},
                                   change=r1["excess_above"] - r0["excess_above"],
                                   change_lo=ds[int(0.025 * len(ds))], change_hi=ds[int(0.975 * len(ds)) - 1]))
    # placebo steps for the main choice (5% window, degree 5)
    for L in PLACEBOS + [LINE]:
        r0 = bunch(P[s]["before"], L, 0.05, 5, boot=0)
        r1 = bunch(P[s]["after"], L, 0.05, 5, boot=0)
        if r0 and r1:
            bunch_placebo.append(dict(segment=s, step_aed=L, excess_above_before=r0["excess_above"],
                                      excess_above_after=r1["excess_above"], change=r1["excess_above"] - r0["excess_above"],
                                      n_before=r0["n_window"], n_after=r1["n_window"]))

# ---------- 3. by quarter and by year ----------
quarter_rows = []
for s in SEGS:
    qs = sorted(H[s])
    for qq in qs:
        h = hist(s, lambda m, qq=qq: m == qq)
        row = dict(segment=s, quarter=qq)
        for w in (0.025, 0.05):
            a, b = above_below(h, LINE, w)
            row[f"above_{w*100:g}pct"], row[f"below_{w*100:g}pct"] = a, b
            row[f"ratio_{w*100:g}pct"] = round(a / b, 3) if b else None
            pr = [above_below(h, L, w) for L in PLACEBOS if abs(L - LINE) >= 2 * nb(LINE, w) * STEP and 1_000_000 <= L <= 3_500_000]
            pr = [a2 / b2 for a2, b2 in pr if b2 >= 10 and a2 >= 1]
            row[f"placebo_median_ratio_{w*100:g}pct"] = round(statistics.median(pr), 3) if pr else None
        row["sales_exactly_2m"] = EXACT_2M[(s, qq)]
        row["sales_within_5pct"] = sum(h[b] for b in range(1_900_000, 2_100_000, STEP))
        quarter_rows.append(row)

year_rows = []
for s in ["ready", "offplan"]:
    for y in range(2016, 2027):
        h = hist(s, lambda m, y=y: m[:4] == str(y))
        r = bunch(h, LINE, 0.05, 5, boot=BOOT)
        pls = []
        for L in [x for x in PLACEBOS if 1_000_000 <= x <= 3_500_000 and abs(x - LINE) >= 200_000]:
            rp = bunch(h, L, 0.05, 5, boot=0)
            if rp:
                pls.append(rp["excess_above"])
        if r:
            year_rows.append(dict(segment=s, year=y, excess_above=r["excess_above"], lo=r["excess_above_lo"], hi=r["excess_above_hi"],
                                  excess_below=r["excess_below"], n_window=r["n_window"],
                                  placebo_p25=sorted(pls)[len(pls) // 4] if pls else None,
                                  placebo_median=statistics.median(pls) if pls else None,
                                  placebo_p75=sorted(pls)[3 * len(pls) // 4] if pls else None))

# ---------- write ----------
os.makedirs(OUT, exist_ok=True)
def write(name, rows):
    if not rows:
        return
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
write("ratios.csv", ratio_rows)
write("ratio_placebos.csv", placebo_rows)
write("ratios_without_exact_step.csv", noexact_rows)
write("bunching.csv", [{k: v for k, v in r.items()} for r in bunch_rows])
write("bunching_placebos.csv", bunch_placebo)
write("by_quarter.csv", quarter_rows)
write("bunching_by_year.csv", year_rows)
def r4(rows):   # 4 decimals, as in the CSVs, so the file is the same on every Python version
    return [{k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()} for r in rows]
json.dump(dict(periods=PERIODS, ratios=r4(ratio_rows), bunching=r4(bunch_rows)), open(os.path.join(OUT, "results.json"), "w"), indent=1, default=float)
print("done")
