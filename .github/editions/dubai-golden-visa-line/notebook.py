# %% [markdown]
# # Dubai's AED 2M line: starter notebook
#
# Registered Dubai home sales by quarter, kind of sale and AED 10,000 price band, made by [Taza](https://taza.ae/) from Dubai
# Land Department open records. Do sales gather just above AED 2,000,000, the property value for the UAE's 10-year Golden
# Visa, since the rule took effect on 3 October 2022? GitHub: [taza-ae/dubai-golden-visa-line](https://github.com/taza-ae/dubai-golden-visa-line)

# %%
import glob
import pandas as pd
import matplotlib.pyplot as plt

def table(path):
    hits = glob.glob(f"/kaggle/input/**/{path.split('/')[-1]}", recursive=True)
    return pd.read_csv(hits[0]) if hits else pd.read_csv(f"https://raw.githubusercontent.com/taza-ae/dubai-golden-visa-line/main/{path}")

c = table("data/sales_by_price_quarter.csv")
c.head()

# %% [markdown]
# ## Sales just above and just below AED 2M, ready homes

# %%
def period(q):
    return "2018-2021" if "2018-Q1" <= q <= "2021-Q4" else ("Oct 2022 on" if q >= "2022-Q4" else None)

r = c[c.segment == "ready"].assign(period=c.quarter.map(period)).dropna(subset=["period"])
above = r[(r.band_from_aed >= 2_000_000) & (r.band_from_aed < 2_100_000)].groupby("period").sales.sum()
below = r[(r.band_from_aed >= 1_900_000) & (r.band_from_aed < 2_000_000)].groupby("period").sales.sum()
print((above / below).round(2))

# %% [markdown]
# ## The same ratio at every AED 100,000 step

# %%
def change(L, k=10):
    a = lambda p: r[(r.period == p) & (r.band_from_aed >= L) & (r.band_from_aed < L + k * 10_000)].sales.sum()
    b = lambda p: r[(r.period == p) & (r.band_from_aed >= L - k * 10_000) & (r.band_from_aed < L)].sales.sum()
    return (a("Oct 2022 on") / b("Oct 2022 on")) / (a("2018-2021") / b("2018-2021")) - 1

steps = pd.Series({L: change(L) for L in range(600_000, 5_000_001, 100_000)})
ax = steps.plot.bar(figsize=(12, 4), color=["#257de0" if L == 2_000_000 else "#a2a9b1" for L in steps.index])
ax.set_xticklabels([f"{L/1e6:.1f}M" for L in steps.index], fontsize=7)
ax.set_ylabel("change in above / below"); plt.show()

# %% [markdown]
# Source: Taza (https://taza.ae), dubai-golden-visa-line. Records: Dubai Land Department open data. CC BY 4.0.
