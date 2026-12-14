# Adolescent Fertility in Ghana and Selected West African Countries, 2000-2024

## Research question
Adolescent Fertility in Ghana and Selected West African Countries, 2000-2024: A Comparison of Trends

## Data
World Bank indicator SP.ADO.TFRT (adolescent fertility rate, births per 1,000 women aged 15-19), downloaded with download_data.py on 2026-12-09. Countries: Ghana (GHA), Nigeria (NGA), Togo (TGO), Cote d'Ivoire (CIV), Burkina Faso (BFA). Reason for choosing them:Togo, Côte d'Ivoire and Burkina Faso all share a border with Ghana. Nigeria doesn't, but it's close, in the same region and the largest country in West Africa..

## Method
Descriptive trend analysis: Descriptive trend analysis. For each country, the script calculates the absolute change, percentage change and compound average annual rate of change in the adolescent fertility rate between 2000 and 2024, and each country's yearly gap from Ghana. It also produces two line charts..

## Files
- download_data.py: downloads the data
- analysis.py: calculates the tables and makes the figures
- data/: the downloaded CSV
- outputs/tables and outputs/figures: results
- paper.pdf: the article [add later]

## How to run
pip3 install -r requirements.txt
python3 analysis.py

## LLM use
I used Claude (Anthropic) to help write and debug the code: download_data.py (saving the data to a folder) and analysis.py (calculations and charts). I checked the results by recalculating Ghana's change by hand and comparing values with the World Bank website. No LLM was used to write the article text.
