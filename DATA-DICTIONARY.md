# Data dictionary

## data/sales_by_price_quarter.csv
Kept home sales (see METHOD.md) by quarter, kind of sale and AED 10,000 price band. Rows with no sales are omitted.

| Column | Type | Meaning |
|---|---|---|
| quarter | text YYYY-Qn | quarter of the registration date |
| segment | text | `ready` (DLD procedure "Sell"), `offplan` ("Sell - Pre registration"), `ready_delayed` ("Delayed Sell", kept apart as a check) |
| band_from_aed | integer | lower edge of the price band, AED, included |
| band_to_aed | integer | upper edge, AED, not included (band_from_aed + 10,000) |
| sales | integer | kept sales with a registered value in the band |

Range: AED 400,000 to 6,000,000; quarters 2016-Q1 to 2026-Q4 (registrations to 10 December 2026).

## data/sales_at_round_prices.csv
Kept sales registered at exactly a multiple of AED 100,000, AED 600,000 to 5,000,000.

| Column | Type | Meaning |
|---|---|---|
| period | text | `before` (2018 to 2021) or `after` (October 2022 to 10 December 2026) |
| segment | text | `ready` or `offplan` |
| price_aed | integer | the round price, AED |
| sales | integer | kept sales at exactly that price in the period |

## data/sales_at_exactly_2m.csv
Kept sales registered at exactly AED 2,000,000: quarter, segment, sales.

## data/cleaning_log.csv
| Column | Meaning |
|---|---|
| step | cleaning step, as in METHOD.md |
| rows | rows dropped or kept at that step |

## results/ratios.csv
Test 1 at AED 2M. One row per kind of sale and band width.

| Column | Meaning |
|---|---|
| segment | kind of sale |
| band_pct | band on each side, % of AED 2M |
| band_aed | the same in AED, rounded to AED 10,000 |
| above_before, below_before, above_after, below_after | sales just above and just below, 2018–2021 and October 2022 to December 2026 |
| ratio_before, ratio_after | above / below |
| change, change_lo, change_hi | ratio_after / ratio_before − 1, with its 95% range |
| placebos, placebos_as_high | other AED 100,000 steps (600k to 5M) with enough sales, and how many changed at least as much |
| placebos_far, placebos_far_as_high | the same, leaving out steps whose bands touch the AED 2M bands |
| perm_p | (placebos_far_as_high + 1) / (placebos_far + 1) |
| placebo_median_change | median change among placebos_far |

## results/ratio_placebos.csv
Test 1 at every other step: segment, band_pct, step_aed, ratio_before, ratio_after, change.

## results/ratios_without_exact_step.csv
Test 1 with 5% bands and sales at exactly the step price left out, at AED 2M and at every placebo step. Also the share of
"just above" sales registered at exactly AED 2,000,000 in each period.

## results/bunching.csv
Test 2 at AED 2M, by kind of sale, left-out window (window_pct, % each side) and polynomial degree. For each period (`_before`,
`_after`): excess_above and excess_below (sales / fitted curve − 1 in the left-out bands above and below), their 95% ranges
(`_lo`, `_hi`), extra_sales_above and extra_sales_below (sales − curve, in sales), n_window (sales in the fitted range).
change, change_lo, change_hi: excess_above after minus before, with its 95% range.

## results/bunching_placebos.csv
Test 2 (5% window, degree 5) at every step: segment, step_aed, excess_above_before, excess_above_after, change, n_before, n_after.

## results/by_quarter.csv
Test 3: for each kind of sale and quarter, sales above and below AED 2M with 2.5% and 5% bands, their ratio, the median ratio of
other steps from AED 1M to 3.5M, sales at exactly AED 2,000,000, and sales within 5% of AED 2M.

## results/bunching_by_year.csv
Test 2 for each year: excess_above with its 95% range (lo, hi), excess_below, n_window, and the 25th, 50th and 75th percentile
of excess_above at other steps from AED 1M to 3.5M in the same year.

## results/results.json
The periods, ratios and bunching rows above in one file.
