# Sensitivity checks

Each row reruns `scripts/analyse.py` with one choice changed (5% bands; bunching with a 5% window and degree 5).

| Variant | Kind of sale | Test | Before → after | Change [95% range] | Other steps as high |
|---|---|---|---|---|---|
| main | ready | ratio 5.0% | 1.21 -> 1.61 | +34% [+19, +49] | 2 of 42 |
| main | offplan | ratio 5.0% | 0.71 -> 1.19 | +67% [+53, +83] | 3 of 42 |
| main | ready | bunching 5% | +0% -> +16% | +16 pts [+7, +25] | |
| main | offplan | bunching 5% | -16% -> +12% | +28 pts [+21, +35] | |
| keep multi-home deals | ready | ratio 5.0% | 1.22 -> 1.63 | +34% [+20, +49] | 3 of 42 |
| keep multi-home deals | offplan | ratio 5.0% | 0.70 -> 1.20 | +72% [+57, +87] | 2 of 42 |
| keep multi-home deals | ready | bunching 5% | +0% -> +17% | +16 pts [+6, +25] | |
| keep multi-home deals | offplan | bunching 5% | -18% -> +13% | +31 pts [+24, +38] | |
| ready incl. delayed | ready | ratio 5.0% | 1.08 -> 1.60 | +48% [+34, +63] | 0 of 42 |
| ready incl. delayed | offplan | ratio 5.0% | 0.71 -> 1.19 | +67% [+53, +83] | 3 of 42 |
| ready incl. delayed | ready | bunching 5% | -6% -> +16% | +22 pts [+13, +30] | |
| ready incl. delayed | offplan | bunching 5% | -16% -> +12% | +28 pts [+21, +36] | |
| before = 2016-21 | ready | ratio 5.0% | 1.20 -> 1.61 | +34% [+22, +48] | 1 of 42 |
| before = 2016-21 | offplan | ratio 5.0% | 0.75 -> 1.19 | +58% [+46, +71] | 2 of 42 |
| before = 2016-21 | ready | bunching 5% | -5% -> +16% | +20 pts [+11, +29] | |
| before = 2016-21 | offplan | bunching 5% | -20% -> +12% | +32 pts [+26, +37] | |
| before = 2018 to Mar 2022 | ready | ratio 5.0% | 1.15 -> 1.61 | +40% [+26, +56] | 0 of 42 |
| before = 2018 to Mar 2022 | offplan | ratio 5.0% | 0.71 -> 1.19 | +67% [+53, +81] | 0 of 42 |
| before = 2018 to Mar 2022 | ready | bunching 5% | -3% -> +16% | +19 pts [+10, +28] | |
| before = 2018 to Mar 2022 | offplan | bunching 5% | -15% -> +12% | +28 pts [+21, +33] | |

Commands:

```bash
python scripts/build_counts.py --keep-multi-home-deals --out alt transactions_*.csv.gz && python scripts/analyse.py --data alt/sales_by_price_month.csv --out alt/results
python scripts/analyse.py --merge-delayed 1 --out alt/merge
python scripts/analyse.py --before 2016-01:2021-12 --out alt/base2016
python scripts/analyse.py --before 2018-01:2022-03 --out alt/base_to_announcement
```
