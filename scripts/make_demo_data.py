"""Write docs/data.json for the interactive page: sales by AED 10,000 band, before and after, per segment.
Usage: python scripts/make_demo_data.py"""
import csv, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = {"before": ("2018-Q1", "2021-Q4"), "after": ("2022-Q4", "2026-Q4")}
LOW, HIGH, STEP = 400_000, 6_000_000, 10_000
out = {"low": LOW, "step": STEP, "periods": P, "segments": {}}
for seg in ("ready", "offplan"):
    out["segments"][seg] = {p: [0] * ((HIGH - LOW) // STEP) for p in P}
for r in csv.DictReader(open(os.path.join(HERE, "..", "data", "sales_by_price_quarter.csv"))):
    if r["segment"] not in out["segments"]:
        continue
    for p, (a, b) in P.items():
        if a <= r["quarter"] <= b:
            out["segments"][r["segment"]][p][(int(r["band_from_aed"]) - LOW) // STEP] += int(r["sales"])
json.dump(out, open(os.path.join(HERE, "..", "docs", "data.json"), "w"), separators=(",", ":"))
print("ok")
