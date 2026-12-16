"""Checks run in GitHub Actions: python tests/test_repo.py (no packages needed)."""
import csv, json, os, subprocess, sys, tempfile, collections

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
fail = []

def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fail.append(msg)

rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "sales_by_price_month.csv"))))
check(set(r["segment"] for r in rows) == {"ready", "offplan", "ready_delayed"}, "three kinds of sale")
check(all(int(r["band_to_aed"]) - int(r["band_from_aed"]) == 10_000 and int(r["band_from_aed"]) % 10_000 == 0 for r in rows), "bands are AED 10,000 and aligned")
check(all(0 <= int(r["sales_at_band_from"]) <= int(r["sales"]) and int(r["sales"]) > 0 for r in rows), "counts are positive and exact <= all")
check(min(r["month"] for r in rows) >= "2016-01" and max(r["month"] for r in rows) <= "2026-12", "months 2016-01 to 2026-12")
check(len({(r["month"], r["segment"], r["band_from_aed"]) for r in rows}) == len(rows), "no repeated cells")
check(set(rows[0].keys()) == {"month", "segment", "band_from_aed", "band_to_aed", "sales", "sales_at_band_from"}, "no column beyond counts")

# the second, separately written count agrees with the published counts
P = {"before": ("2018-01", "2021-12"), "between": ("2022-01", "2022-09"), "after": ("2022-10", "2026-12")}
B = {"b2m_below5": (1900000, 2000000), "b2m_above5": (2000000, 2100000), "b2m_below2_5": (1950000, 2000000),
     "b2m_above2_5": (2000000, 2050000), "b1_5m_below5": (1420000, 1500000), "b1_5m_above5": (1500000, 1580000),
     "b3m_below5": (2850000, 3000000), "b3m_above5": (3000000, 3150000)}
mine = collections.Counter()
for r in rows:
    for p, (a, b) in P.items():
        if a <= r["month"] <= b:
            lo = int(r["band_from_aed"])
            for k, (x, y) in B.items():
                if x <= lo < y:
                    mine[(r["segment"], p, k)] += int(r["sales"])
            if lo == 2_000_000:
                mine[(r["segment"], p, "b2m_exact")] += int(r["sales_at_band_from"])
second = [r for r in csv.DictReader(open(os.path.join(ROOT, "results", "second_count.csv"))) if r["band"] != "total"]
diff = [r for r in second if mine[(r["segment"], r["period"], r["band"])] != int(r["sales"])]
check(len(second) == 81 and not diff, f"second count agrees on {len(second) - len(diff)} of {len(second)} cells")

# analyse.py reproduces the published results exactly
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "analyse.py"), "--out", tmp], check=True, stdout=subprocess.DEVNULL)
    for name in sorted(os.listdir(os.path.join(ROOT, "results"))):
        if name in ("second_count.csv", "SENSITIVITY.md"):
            continue
        same = open(os.path.join(tmp, name), "rb").read() == open(os.path.join(ROOT, "results", name), "rb").read()
        check(same, f"results/{name} reproduces")

# the headline in the README is the one in the results
main = next(r for r in csv.DictReader(open(os.path.join(ROOT, "results", "ratios.csv"))) if r["segment"] == "ready" and r["band_pct"] == "5.0")
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
check(f"**{float(main['ratio_after']):.2f} to 1**" in readme and f"**{float(main['ratio_before']):.2f} to 1**" in readme, "README headline matches results/ratios.csv")
check(f"only {main['placebos_far_as_high']} of {main['placebos_far']} other" in readme, "README placebo count matches")
json.load(open(os.path.join(ROOT, "docs", "data.json")))
check(True, "docs/data.json parses")

sys.exit(1 if fail else 0)
