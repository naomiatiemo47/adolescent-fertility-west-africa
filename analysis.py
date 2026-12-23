"""Adolescent fertility analysis. Run after download_data.py:  python analysis.py
Requires: pip install pandas matplotlib
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

START, END = 2000, 2024
REF = "GHA"
# Write your own titles and source note here (also used or repeated in the paper)
TITLE_RATES = "Trends in Adolescent Fertility Rates across Selected West African Countries (2000–2024)"
TITLE_GAP = "Comparison of Adolescent Fertility Rates Relative to Ghana\n across Selected West African Countries (2000–2024)"
root = Path(__file__).resolve().parent
figs, tabs = root / "outputs" / "figures", root / "outputs" / "tables"
figs.mkdir(parents=True, exist_ok=True)
tabs.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(root / "data" / "adolescent_fertility_long.csv")
df = df[df["year"].between(START, END)]
wide = df.pivot(index="year", columns="iso3", values="adolescent_fertility_rate")
assert list(wide.index) == list(range(START, END + 1)), "Years are missing"
assert not wide.isna().any().any(), "Missing values found"

first, last = wide.loc[START], wide.loc[END]
summary = pd.DataFrame({
    f"rate_{START}": first,
    f"rate_{END}": last,
    "absolute_change": last - first,
    "percent_change": (last / first - 1) * 100,
    # compound average annual rate of change, in percent
    "annual_rate_of_change": ((last / first) ** (1 / (END - START)) - 1) * 100,
})
summary.round(2).to_csv(tabs / "summary.csv")
print(summary.round(2).to_string())

# Positive gap = the country's rate is higher than Ghana's
gap = wide.drop(columns=REF).sub(wide[REF], axis=0)
gap.round(2).to_csv(tabs / "gap_from_ghana.csv")
print(gap.loc[[START, END]].round(2).to_string())


def plot(data, title, ylabel, filename):
    ax = data.plot(figsize=(8, 5))
    ax.set(title=title, xlabel="Year", ylabel=ylabel)
    ax.legend(title="Country code")
    plt.tight_layout()
    plt.savefig(figs / filename, dpi=300)
    plt.close()


plot(wide, TITLE_RATES, "Births per 1,000 women aged 15-19", "rates.png")
plot(gap, TITLE_GAP, "Difference from Ghana (births per 1,000)", "gap.png")

# Average annual rate of change by period
periods = [(2000, 2010), (2010, 2015), (2015, 2024)]
results = {}
for start, end in periods:
    rate = ((wide.loc[end] / wide.loc[start]) ** (1 / (end - start)) - 1) * 100
    results[f"{start}-{end}"] = rate

pd.DataFrame(results).round(2).to_csv(tabs / "period_change.csv")
