# Method

## Question

Do registered home sales in Dubai gather just above AED 2,000,000, the property value that lets an owner apply for the UAE's
10-year Golden Visa, and did that change when the AED 2M property route took effect?

## The rule and the periods

The dates and their sources are in [RULE-HISTORY.md](RULE-HISTORY.md). In short:

- From 2019 the only property route for investors was a 5-year visa for property worth AED 5M or more, bought with the
  investor's own money. No official page we found shows an AED 2M property route for investors before 2022.
- On 18 April 2022 the Cabinet approved the regulations that set a 10-year Golden Residence for property worth AED 2M or more,
  including off-plan homes from approved developers and homes bought with a loan from approved banks.
- The new visa system took effect on 3 October 2022 (as announced by the federal residency authority and reported by the
  press; the Cabinet text says the regulations took force 90 days after publication in the Official Gazette).

Periods used (by registration date):

| Period | Months | Role |
|---|---|---|
| before | January 2018 to December 2021 | no AED 2M route, not yet announced |
| between | January to September 2022 | announced in April, not in force; reported, not used in the main comparison |
| after | October 2022 to 10 December 2026 | AED 2M route in force (the counts start on 1 October; two days early) |

Checks move the base period to 2016–2021 and to January 2018 – March 2022.

## Records

Dubai Land Department open transactions register, file dated 11 December 2026 (two gzip CSV parts), from the Dubai Data portal
under the Dubai Open Data Licence. Sales are rows with `trans_group_en` "Sales". Registered sales run to 10 December 2026.

## Which sales are kept

| Step | Rule | Rows |
|---|---|---|
| Sales in the file | `trans_group_en` = Sales | 1,398,826 |
| Kind of sale | `procedure_name_en` "Sell" → ready; "Sell - Pre registration" → off-plan; "Delayed Sell" → kept apart as a check. Other procedures (developer registrations, lease-to-own, payment plans, land added by sale) are left out | −73,182 |
| Homes only | flats and stacked townhouses (`property_type_en` Unit) and villas with residential use. Land, offices, shops, hotel rooms and hotel apartments are left out | −258,456 |
| From 2016 | registration date on or after 1 January 2016 | −249,462 |
| Price | registered value above zero | 0 |
| Repeated rows | rows equal in date, procedure, DLD area, project number, building name, size, rooms, sub-type and value, differing only in transaction id, count once | −28,908 |
| Multi-home deals | rows of one kind of sale on one day in one project (or building, or DLD area for villas outside a registered project) that share the same registered value are dropped as a group: the value is usually the total of a deal, not the price of one home | −43,670 |
| Kept | ready 222,876 · off-plan 476,082 · delayed sell 46,190 | 745,148 |

Why "Delayed Sell" is apart: it registers the title of a home at handover for a sale agreed earlier, so its date is not the
date the price was set. Counting it with ready sales makes the result larger (see the checks), so the main result leaves it
out.

What the counts are: `data/sales_by_price_quarter.csv`, sales by quarter, kind of sale and AED 10,000 price band from AED 400,000
to 6,000,000. Two small files hold the sales registered at exactly a round price, which some checks need:
`data/sales_at_round_prices.csv` (each AED 100,000 step, before and after the rule) and `data/sales_at_exactly_2m.csv`
(by quarter). Everything else is computed from these three files. The periods begin and end with a quarter, so nothing is
lost against counts by month.

## Test 1: above per below, against every other round price

For a price step L and a band of k AED 10,000 steps on each side:

- above = sales in [L, L + k×10,000), below = sales in [L − k×10,000, L);
- ratio = above / below, in each period;
- change = ratio after / ratio before − 1, with a 95% range from the usual standard error of a log ratio of counts,
  √(1/a₀ + 1/b₀ + 1/a₁ + 1/b₁).

Bands are 1%, 2.5%, 5% and 10% of the step, rounded to AED 10,000. The same is computed at every AED 100,000 step from
AED 600,000 to 5,000,000 (the placebo steps). Steps whose bands touch the AED 2M bands are shown but not counted. The share of
placebo steps whose change is at least as large as at AED 2M works as a rough p-value; with 42 steps the smallest possible is
about 0.02.

Repeated with sales at exactly the step price left out (at AED 2M and at every placebo step), to see whether the result is only
the round-number heap.

## Test 2: bunching estimate

The standard approach for prices around a notch (Chetty and others 2011; Kleven and Waseem 2013; Kopczuk and Munroe 2015 on
property transfer taxes):

1. Count sales in AED 10,000 bands from 60% to 140% of the step.
2. Fit, by least squares, a polynomial of degree 5 in price (3 and 7 as checks) plus three round-price effects (bands that start
   at a multiple of AED 500,000, of 100,000 and of 50,000), leaving out the bands within ±5% of the step (±2.5% and ±10% as checks).
3. The counterfactual in the left-out bands is the fitted curve, round-price effects included, so the ordinary heap at a round
   number is not counted as excess.
4. Excess above = (sales − curve) / curve in the bands just above the step; the same below.
5. 95% ranges: refit on 200 Poisson redraws of the counts (fixed seed). The change between periods uses paired redraws.

Run for both periods, for each year, and at every placebo step.

## Test 3: timing

The ratio with 2.5% and 5% bands for each quarter from 2016, beside the median ratio of the other AED 100,000 steps from
AED 1M to 3.5M in the same quarter (`results/by_quarter.csv`), and the bunching excess for each year (`results/bunching_by_year.csv`).

## Second count

`scripts/check_counts.py` was written from a written description of the rules only, without reading `build_counts.py`, and does
every step in SQL (SQLite). It counts the AED 2M, 1.5M and 3M bands for each kind of sale and period. The two scripts agree on all
81 cells. The second count also found a fault in the first version of the multi-home rule (villas with neither a project number
nor a building name were grouped across the whole city); both scripts were corrected the same way, and that changed 301 ready
sales.

## Not done

- No model of buyers or of visa numbers: the register has neither.
- No split by area, building or size: this repository is city counts by price only.
- No adjustment for price growth beyond comparing each step with its neighbours (tests 1 and 2) and with other steps.

## References

- Chetty, R., Friedman, J., Olsen, T., Pistaferri, L. (2011). Adjustment costs, firm responses, and micro vs. macro labor
  supply elasticities. *Quarterly Journal of Economics* 126(2).
- Kleven, H., Waseem, M. (2013). Using notches to uncover optimization frictions and structural elasticities. *Quarterly Journal
  of Economics* 128(2).
- Kopczuk, W., Munroe, D. (2015). Mansion tax: the effect of transfer taxes on the residential real estate market. *American
  Economic Journal: Economic Policy* 7(2).
