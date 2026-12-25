# Adolescent Fertility in Ghana and Selected West African Countries, 2000-2024

## Research question
Adolescent Fertility in Ghana and Selected West African Countries, 2000-2024: A Comparison of Trends

## Data
World Bank indicator SP.ADO.TFRT (adolescent fertility rate, births per 1,000 women aged 15-19), downloaded with download_data.py on 2026-12-09. Countries: Ghana (GHA), Nigeria (NGA), Togo (TGO), Cote d'Ivoire (CIV), Burkina Faso (BFA). Reason for choosing them: Ghana was selected as the reference country. Burkina Faso, Côte d’Ivoire and Togo were included because they share borders with Ghana. Nigeria was included as a neighbouring West African country with a large population, providing an additional regional comparison.
## Method
Descriptive trend analysis: Descriptive trend analysis. For each country, the script calculates the absolute change, percentage change and compound average annual rate of change in the adolescent fertility rate between 2000 and 2024, and each country's yearly gap from Ghana. It also produces two line charts..

## Files
- download_data.py: downloads the data
- analysis.py: calculates the tables and makes the figures
- data/: the downloaded CSV
- outputs/tables and outputs/figures: results
- paper.pdf: Adolescent Fertility Study Final paper.pdf

## How to run
pip3 install -r requirements.txt
python3 download_data.py
python3 analysis.py

## LLM use
I used Claude (Anthropic) to help write and debug the code: download_data.py (saving the data to a folder) and analysis.py (calculations and charts). I checked the results by recalculating Ghana's change by hand and comparing values with the World Bank website. No LLM was used to write the article text.

## Outputs

The analysis generates the following results:

- `summary.csv` – Summary of adolescent fertility rates in 2000 and 2024, including absolute and percentage changes.
- `gap_from_ghana.csv` – Annual differences between Ghana and each of the four comparison countries.
- `period_change.csv` – Average annual percentage changes across the periods 2000–2010, 2010–2015 and 2015–2024.
- `rates.png` – Figure showing adolescent fertility trends across the five countries (2000–2024).
- `gap.png` – Figure comparing the differences in adolescent fertility rates between Ghana and the comparison countries.
