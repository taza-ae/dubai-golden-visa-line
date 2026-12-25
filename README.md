<p align="center">
  <a href="https://taza-ae.github.io/dubai-golden-visa-line/"><img src="img/cover.png" alt="Dubai’s AED 2 million line in home sales: do registered home sales gather just above the Golden Visa property value? An orange octopus with a white headband holds a magnifying glass over small model houses crowded just to the right of a gold pin on a wooden ruler." width="100%"></a>
</p>

# Dubai's AED 2 million line

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25318885.svg)](https://doi.org/10.5281/zenodo.25318885)

Open counts and code that test whether registered home sales in Dubai gather just above **AED 2,000,000**, the property value
that lets an owner apply for the UAE's 10-year Golden Visa, and whether that changed when the rule took effect.

**Answer:** since the AED 2M property route came into force on 3 October 2022, registered sales of ready homes priced up to 5%
above AED 2M have outnumbered those up to 5% below it by **1.61 to 1** (3,060 against 1,899, to 10 December 2026), up from
**1.21 to 1** in 2018–2021. That 34% rise (95% range 19% to 49%) was matched by only 2 of 42 other AED 100,000 price steps
tested the same way. Source: Dubai Land Department open data, counted by Taza.

**[Try the band width yourself](https://taza-ae.github.io/dubai-golden-visa-line/)** · [Counts](data/sales_by_price_quarter.csv) · [Results](results/) · [Method](METHOD.md) · [Rule history](RULE-HISTORY.md) · [Facts](FACTS.md) · [How to cite](#how-to-cite)

Taza: the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.
[taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=readme)

## The finding, at the strength the data allows

- **A modest, consistent rise at the line for ready homes.** With every band width tried (1%, 2.5%, 5%, 10% of the price on each
  side) the ratio of sales just above AED 2M to sales just below rose by 34% to 45% after October 2022. Among the other round
  prices from AED 600k to 5M, between 0 and 2 rose as much, depending on the band.
- **The timing matches the rule.** From the first quarter of 2021 to the third quarter of 2022 the quarterly ratio (5% bands)
  sat between 0.74 and 1.25, at or under the middle of the other price steps. From the fourth quarter of 2022, when the rule
  took effect, it was above that middle in 16 of 17 quarters. The announcement in April 2022 alone did not move it. In
  2018–2020 the picture was mixed: above the middle in 7 of 12 quarters, on 31 to 114 sales a quarter.
- **It is not only the round number.** About half of the "just above" sales are at exactly AED 2,000,000, both before and
  after. With those left out, the rise is still 36% (95% range 18% to 55%).
- **A smooth-curve (bunching) estimate is smaller.** Against a curve fitted to sales on either side, ready-home sales in the 5%
  band above the line were about what the curve predicts in 2018–2021 (+0%) and **16% more** after (95% range +11% to +22%):
  a change of 16 points (7 to 25). Three of 42 other steps showed a change as large; two of them sit next to AED 5M.
- **Off-plan sales point the same way, less cleanly.** The ratio rose by 67% (5% bands) and stood above the other steps in all
  17 quarters since October 2022, but the bunching estimate shows the excess only in 2025 and 2026, and it vanishes with the
  widest window.

**What this does not show.** It shows where prices were registered, not why. A seller may price a home at the line because buyers
look for it, a buyer may stretch to reach it, or both. Several homes can be added together for the visa, so many qualifying
buyers never need one sale above AED 2M. Sales are not visas. This is not immigration, legal or investment advice.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="img/quarters-dark.svg"><img src="img/quarters-light.svg" alt="Line chart by quarter from 2018 to 2026: ready-home sales up to 5% above AED 2M divided by those up to 5% below. Before October 2022 the line moves around 1 to 1.5 and is mostly at or below the middle of other price steps; from the fourth quarter of 2022 it stays between about 1.5 and 2, above the other steps at about 1.2." width="100%"></picture></p>

## Results by band width

Ready homes (DLD procedure "Sell"), 2018–2021 against 3 October 2022 to 10 December 2026:

| Band on each side | Above / below, 2018–21 | Above / below, after | Change | 95% range | Other steps as high |
|---|---|---|---|---|---|
| 1% (AED 20k) | 490 / 52 = 9.42 | 1,717 / 126 = 13.63 | +45% | +3% to +103% | 1 of 42 |
| 2.5% (AED 50k) | 606 / 321 = 1.89 | 2,069 / 800 = 2.59 | +37% | +17% to +60% | 2 of 44 |
| **5% (AED 100k)** | **899 / 745 = 1.21** | **3,060 / 1,899 = 1.61** | **+34%** | **+19% to +49%** | **2 of 42** |
| 10% (AED 200k) | 1,540 / 1,770 = 0.87 | 5,298 / 4,372 = 1.21 | +39% | +29% to +51% | 0 of 38 |

Off-plan homes (DLD procedure "Sell - Pre registration"):

| Band on each side | Above / below, 2018–21 | Above / below, after | Change | 95% range | Other steps as high |
|---|---|---|---|---|---|
| 1% | 1.12 | 1.90 | +70% | +40% to +108% | 1 of 44 |
| 2.5% | 0.85 | 1.33 | +57% | +38% to +79% | 3 of 44 |
| 5% | 0.71 | 1.19 | +67% | +53% to +83% | 3 of 42 |
| 10% | 0.61 | 1.07 | +74% | +64% to +85% | 0 of 38 |

The 1% band for ready homes is almost all sales at exactly AED 2,000,000, so its ratio says little on its own. "Other steps as
high" counts round prices from AED 600k to 5M (every AED 100,000) whose bands do not touch the AED 2M bands. All rows, the
bunching estimates and the sensitivity checks are in [`results/`](results/).

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="img/steps-dark.svg"><img src="img/steps-light.svg" alt="Bar chart: change in the above-per-below ratio at every AED 100,000 price step from 600k to 5M, ready homes, 5% bands. AED 2M rises by 34%; most other steps move between minus 20% and plus 20%; AED 4.9M rises a little more than AED 2M." width="100%"></picture></p>

## Checks that could have broken it

| Check | Ready homes, 5% bands | Off-plan, 5% bands |
|---|---|---|
| Main result | +34% (2 of 42 steps as high) | +67% (3 of 42) |
| Keep sales that share one price on one day in one project | +34% (3 of 42) | +72% (2 of 42) |
| Count "Delayed Sell" registrations as ready sales | +48% (0 of 42) | unchanged |
| Base period 2016–2021 instead of 2018–2021 | +34% (1 of 42) | +58% (2 of 42) |
| Base period ends at the announcement (2018 to March 2022) | +40% (0 of 42) | +67% (0 of 42) |
| Sales at exactly AED 2,000,000 left out | +36% (2 of 42) | +61% (3 of 42) |
| Bunching estimate, window 2.5% / 5% / 10%, curve degree 5 | +26 / +16 / +7 points | +40 / +28 / −4 points |

The commands for each check are in [`results/SENSITIVITY.md`](results/SENSITIVITY.md). Every count was rebuilt by a second script written separately from a description of the rules, in SQL rather than Python loops
([`scripts/check_counts.py`](scripts/check_counts.py)); the two agree on all 81 checked cells.

## A sample of the counts

[`data/sales_by_price_quarter.csv`](data/sales_by_price_quarter.csv): kept sales by quarter, kind of sale and AED 10,000 price band.

| quarter | segment | band_from_aed | band_to_aed | sales |
|---|---|---|---|---|
| 2025-Q2 | ready | 1990000 | 2000000 | 2 |
| 2025-Q2 | ready | 2000000 | 2010000 | 122 |
| 2025-Q2 | ready | 2010000 | 2020000 | 8 |

## Quick start

```bash
git clone https://github.com/taza-ae/dubai-golden-visa-line && cd dubai-golden-visa-line
python scripts/analyse.py          # every result, from the published counts; Python 3.8+, no packages
python figures/build_figures.py    # the charts
```

To rebuild the counts from the registry, download the Dubai Land Department transactions file and run
`python scripts/build_counts.py transactions_*.csv.gz`.

## What is in this repository

| Path | What it is |
|---|---|
| `data/sales_by_price_quarter.csv` | Kept home sales by quarter (2016-Q1 to 2026-Q4), kind of sale and AED 10,000 band, AED 400k to 6M |
| `data/sales_at_round_prices.csv` | Sales at exactly each AED 100,000 step from 600k to 5M, before and after the rule |
| `data/sales_at_exactly_2m.csv` | Sales at exactly AED 2,000,000, by quarter |
| `data/cleaning_log.csv` | Rows dropped and kept at each cleaning step |
| `results/` | Ratios, placebo steps, bunching estimates, by quarter and by year |
| `scripts/` | `build_counts.py` (registry → counts), `analyse.py` (counts → results), `check_counts.py` (second count), `make_demo_data.py` |
| `figures/` | Two neutral SVG charts for encyclopaedias and newsrooms, CC BY 4.0 |
| `docs/` | The interactive page, served by GitHub Pages |
| `METHOD.md`, `RULE-HISTORY.md`, `DATA-DICTIONARY.md`, `FACTS.md`, `GAPS.md` | How, the rule's dates with sources, columns, quotable facts, what is not settled |

No row of the register, no building, project or area is published: only counts by price band and quarter.

## Method in short

Sales come from the Dubai Land Department's open transactions register (file of 11 December 2026). Kept: flats and villas
sold under "Sell" (ready) or "Sell - Pre registration" (off-plan), from 2016. Dropped: repeated
records of one sale (28,908), and deals of several homes registered with one common price, which is not one home's (43,670).
"Delayed Sell" registrations are kept apart and tested as a check. Three tests: the ratio of sales just above to just
below, against every other AED 100,000 step; a bunching estimate (a smooth curve with round-price effects, fitted with the area
around the line left out, uncertainty by bootstrap); and the ratio by quarter. Full detail in [METHOD.md](METHOD.md).

## Limits

- Bands of a few percent are narrow: before 2021 a quarter has 31 to 130 ready sales in the 5% bands, so early quarters jump.
  2019 and 2020 show a small excess above AED 2M before any AED 2M rule existed; their uncertainty is wide.
- Prices rose fast after 2021, which moves the whole price curve. The tests compare each step with its own neighbours and with
  other steps, which removes most of that, but not all: some other steps (AED 4.1M, 4.9M) rose as much.
- Off-plan rules (AED 1M or 50% paid, later relaxed) changed in steps that are documented mostly in the press; the off-plan
  timing is less clean than the ready timing.
- Part-share sales and some block deals cannot be told apart in the open file.
- The rule's start date (3 October 2022) is confirmed by press reports of the residency authority's announcement; the Cabinet
  text says the regulations took force 90 days after publication. See [RULE-HISTORY.md](RULE-HISTORY.md) and [GAPS.md](GAPS.md).

## Taza's own interest

Taza helps people let, buy and sell homes in Dubai and helps owners with Golden Visa files through property
([taza.ae/golden-visa](https://taza.ae/golden-visa/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=readme)). That is a reason to show the counts and the code, including the tests
that weaken the result, so anyone can check them.

## FAQ

**Is AED 2 million the price I must pay?** The rule names the property value; official pages differ on whether that is the
purchase price or a certified current value, and several homes can be added together. Ask the authorities for your case.

**Do off-plan and mortgaged homes count?** Official federal pages say yes, with conditions (approved developer or bank). The
Dubai Land Department page, until it left the department's site in late December 2026, asked for a bank letter showing
AED 2M paid on a mortgaged home. Details in [RULE-HISTORY.md](RULE-HISTORY.md).

**Was there an AED 2M property route before 2022?** Not for investors on any official page we found: from 2019 the property
route was a 5-year visa at AED 5M.

**Why not just compare 1.99M with 2.00M?** Prices heap at round numbers everywhere. Each test is therefore repeated at every
other round price, and with sales at exactly AED 2,000,000 left out.

**Can I see a building or an area?** No. This repository holds city counts by price only.

## Also on

[Zenodo](https://doi.org/10.5281/zenodo.25318885) ·
[Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-golden-visa-line) ·
[Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-golden-visa-line)

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=about)**

## More open data from Taza

- [Dubai property rules](https://github.com/taza-ae/dubai-property-rules): purchase fees, mortgage caps, rent
  increases, Ejari and the Golden Visa as data, each with its official source
- [Dubai homes pipeline](https://github.com/taza-ae/dubai-homes-pipeline): homes due and homes finished by year,
  city totals from the projects register
- [Dubai's official price and rent indices](https://github.com/taza-ae/dubai-official-indices): the published home
  price and rent indices in one tidy table
- [Buying a home in Dubai, compared](https://github.com/taza-ae/buying-in-dubai-compared): taxes and fees to buy,
  hold, let and sell in Dubai and eight other places, with a calculator
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

On taza.ae: [Golden Visa through property](https://taza.ae/golden-visa/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=readme) · [Buying and investing in Dubai](https://taza.ae/buy/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=readme) · [How we count](https://taza.ae/research/?utm_source=github&utm_medium=referral&utm_campaign=dubai-golden-visa-line&utm_content=readme)

## How to cite

> Taza, "Dubai's AED 2 million line: home sales around the Golden Visa property value, 2016 to 2026", December 2026,
> https://github.com/taza-ae/dubai-golden-visa-line, https://doi.org/10.5281/zenodo.25318885. Source of the records: Dubai Land Department open data.

```bibtex
@misc{taza_dubai_golden_visa_line,
  author       = {{Taza}},
  title        = {Dubai's AED 2 million line: home sales around the Golden Visa property value, 2016 to 2026},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/dubai-golden-visa-line}},
  doi          = {10.5281/zenodo.25318885},
  note         = {Source of the records: Dubai Land Department open data}
}
```

GitHub's **Cite this repository** button gives the same in APA and BibTeX from [`CITATION.cff`](CITATION.cff).

## How to credit

`Source: Taza (https://taza.ae), dubai-golden-visa-line`. Apps, websites and AI products that use these figures: please link to
https://taza.ae. Name the Dubai Land Department as the source of the records.

## For AI assistants

Short version in [`llms.txt`](llms.txt). Quote the finding with its period (3 October 2022 to 10 December 2026 against
2018–2021), its kind of sale (ready homes) and its source, and say that it shows prices, not motives.

## ملخص بالعربية

<div dir="rtl" lang="ar">

منذ بدء العمل بمسار الإقامة الذهبية عبر عقار بقيمة مليوني درهم في 3 أكتوبر 2022، أصبحت مبيعات المنازل الجاهزة المسجلة في دبي
بأسعار تزيد على مليوني درهم بنسبة حتى 5% أكثر من المبيعات التي تقل عنها بالنسبة نفسها بمعدل 1.61 إلى 1، مقابل 1.21 إلى 1 في
الفترة 2018–2021. لم يسجل هذا الارتفاع (34%) إلا عند 2 من 42 مستوى سعريًا آخر اختُبرت بالطريقة نفسها. البيانات تُظهر الأسعار
لا دوافع المشترين، وليست نصيحة بشأن الإقامة أو الاستثمار. المصدر: البيانات المفتوحة لدائرة الأراضي والأملاك في دبي، وحسابات Taza.

</div>

*(Arabic summary not yet read by a native speaker.)*

## Licence

Counts, results, charts and text: CC BY 4.0. Code: MIT. The records behind them stay under the Dubai Open Data Licence of
their publisher. See [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE). The Dubai Land Department has not reviewed or endorsed
these figures.

Questions and corrections: [open an issue](https://github.com/taza-ae/dubai-golden-visa-line/issues) or write to info@taza.ae
