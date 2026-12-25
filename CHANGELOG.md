# Changelog

## 1.1.2 (25 December 2026)

No change in the data or the results.

- `RULE-HISTORY.md`: the Dubai Land Department's Golden Visa service page was no longer on dubailand.gov.ae on
  25 December 2026. Its row now links the Internet Archive's copy of 23 December 2026 and says so; what the page said
  is unchanged. The README answer about mortgaged homes says the same.

## 1.1.1 (25 December 2026)

No change in the data or the results.

- `METHOD.md` and the README describe which sales are kept in general terms. The steps and their row counts stay.

## 1.1.0 (24 December 2026)

- The counts are now by quarter instead of by month: `data/sales_by_price_quarter.csv` replaces
  `data/sales_by_price_month.csv`. A month and a narrow band often held a single sale, with its exact price beside it.
- The number of sales at an exact price is kept only where the tests need it: `data/sales_at_round_prices.csv` and
  `data/sales_at_exactly_2m.csv`.
- No result changed: every table in `results/` is computed from the new files and comes out the same to the last digit.

## 1.0.2 (December 2026)

- First release archived on Zenodo, with a DOI. No change in the data.

## 1.0.1 (December 2026)
- Same data and results. results.json rounded to 4 decimals like the CSVs, so it repeats on every Python version; Kaggle title, subtitle and file notes.

## 1.0.0 (December 2026)
- First edition. Sales registered 1 January 2016 to 10 December 2026, Dubai Land Department transactions file of 11 December 2026.
