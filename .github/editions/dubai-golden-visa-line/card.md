<!--hf-->
<p align="center"><a href="https://taza-ae.github.io/dubai-golden-visa-line/"><img src="img/quarters-light.svg" alt="Ready-home sales in Dubai just above AED 2M per sale just below, by quarter, 2018 to 2026." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Dubai's AED 2 million line

Registered home sales in Dubai by quarter, kind of sale (ready or off-plan) and AED 10,000 price band, 2016 to 2026, with the
results of tests of whether sales gather just above **AED 2,000,000**, the property value for the UAE's 10-year Golden Visa.
Counted by [Taza](https://taza.ae/) from open records of the Dubai Land Department.

**Finding:** since the AED 2M property route took effect on 3 October 2022, ready-home sales up to 5% above AED 2M have
outnumbered those up to 5% below by 1.61 to 1, up from 1.21 to 1 in 2018–2021; only 2 of 42 other AED 100,000 price steps rose
as much. It shows where prices were registered, not why. Not immigration or investment advice.

[Interactive chart](https://taza-ae.github.io/dubai-golden-visa-line/) · [GitHub]({{GITHUB_URL}}) · [Golden Visa through property on taza.ae](https://taza.ae/golden-visa/) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-golden-visa-line)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-golden-visa-line)<!--/kaggle-->

## This edition

Sales registered 1 January 2016 to 10 December 2026. Synced from GitHub release [{{REF}}]({{RELEASE_URL}}).

## Files

| File | Rows | What a row is |
|---|---|---|
| `data/sales_by_price_quarter.csv` | {{ROWS:data/sales_by_price_quarter.csv}} | Kept sales in one quarter, one kind of sale and one AED 10,000 band (AED 400k to 6M) |
| `data/sales_at_round_prices.csv` | {{ROWS:data/sales_at_round_prices.csv}} | Sales at exactly one AED 100,000 step, before or after the rule |
| `data/sales_at_exactly_2m.csv` | {{ROWS:data/sales_at_exactly_2m.csv}} | Sales at exactly AED 2,000,000 in one quarter |
| `data/cleaning_log.csv` | {{ROWS:data/cleaning_log.csv}} | One cleaning step and its row count |
| `results/ratios.csv` | {{ROWS:results/ratios.csv}} | Sales just above / just below AED 2M, before and after, for one kind of sale and band width, with the placebo count |
| `results/by_quarter.csv` | {{ROWS:results/by_quarter.csv}} | One kind of sale in one quarter |
| `results/bunching.csv` | {{ROWS:results/bunching.csv}} | A bunching estimate at AED 2M for one window and curve degree |

Columns are described in `DATA-DICTIONARY.md`; the cleaning rules and tests in `METHOD.md`; the rule's dates and sources in
`RULE-HISTORY.md`. No row of the register, building, project or area is included.

## Load

<!--hf-->
```python
from datasets import load_dataset
counts = load_dataset("{{HF_ID}}/dubai-golden-visa-line", "sales_by_price_quarter", split="train").to_pandas()
```
<!--/hf-->
<!--kaggle-->
`kagglehub.dataset_download("{{KAGGLE_ID}}/dubai-golden-visa-line")`.
<!--/kaggle-->

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

## How to credit

> {{CREDIT}}. Records: Dubai Land Department open data. Licence: CC BY 4.0.

Taza: the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.
Questions and corrections: [open an issue on GitHub]({{GITHUB_URL}}/issues) or write to info@taza.ae.

To cite: Taza, "Dubai's AED 2 million line: home sales around the Golden Visa property value",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_dubai_golden_visa_line,
  author       = {{Taza}},
  title        = {Dubai's AED 2 million line: home sales around the Golden Visa property value},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-golden-visa-line}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), dubai-golden-visa-line}
}
```
