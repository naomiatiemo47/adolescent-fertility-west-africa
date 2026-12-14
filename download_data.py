"""Download adolescent fertility rate (SP.ADO.TFRT) from the World Bank API
and check coverage. Run from the project root:  python download_data.py

Requires: pip install requests pandas
"""
from datetime import date
from pathlib import Path

import pandas as pd
import requests

# ---- EDIT THESE: your own choices, to be justified in the paper -------------
COUNTRIES = ["GHA", "NGA", "TGO", "CIV", "BFA"]  # placeholder comparison set (ISO3 codes)
START_YEAR, END_YEAR = 2000, 2024          # END_YEAR is checked for missing values
# -----------------------------------------------------------------------------

INDICATOR = "SP.ADO.TFRT"  # births per 1,000 women aged 15-19
URL = f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}/indicator/{INDICATOR}"

out_dir = Path(__file__).resolve().parent / "data"
print("Saving files to:", out_dir)
out_dir.mkdir(exist_ok=True)


def fetch_all() -> list[dict]:
    """Fetch every page of results from the API."""
    records, page = [], 1
    while True:
        params = {"format": "json", "date": f"{START_YEAR}:{END_YEAR}",
                  "per_page": 1000, "page": page}
        resp = requests.get(URL, params=params, timeout=30)
        resp.raise_for_status()
        payload = resp.json()
        if len(payload) < 2 or payload[1] is None:
            raise RuntimeError(f"Unexpected API response: {payload}")
        meta, rows = payload
        records.extend(rows)
        if page >= meta["pages"]:
            return records
        page += 1


rows = fetch_all()
df = pd.DataFrame(
    {
        "country": [r["country"]["value"] for r in rows],
        "iso3": [r["countryiso3code"] for r in rows],
        "year": [int(r["date"]) for r in rows],
        "adolescent_fertility_rate": [r["value"] for r in rows],
    }
).sort_values(["iso3", "year"]).reset_index(drop=True)

df.to_csv(out_dir / "adolescent_fertility_long.csv", index=False)
(out_dir / "retrieval_date.txt").write_text(
    f"Indicator {INDICATOR} downloaded from the World Bank API on {date.today()}\n"
)

# Coverage check: which country-years are missing?
wide = df.pivot(index="year", columns="iso3", values="adolescent_fertility_rate")
print(wide.round(1).to_string())
print("\nMissing values per country:")
print(wide.isna().sum().to_string())
print("\nLatest year with data for ALL countries:",
      wide.dropna().index.max())
