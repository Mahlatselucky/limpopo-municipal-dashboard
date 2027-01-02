# Limpopo Municipal Finance Dashboard

[View the dashboard on Tableau Public](https://public.tableau.com/app/profile/mahlatse.mphelo/viz/LimpopoMunicipalFinanceDashboard/Dashboard1)

I compared Polokwane with five other Limpopo municipalities on money owed
to them, audit outcomes and spending problems.

## Findings (year ending June 2025)

1. In all six municipalities, more than 70% of the money owed was over a year old.
2. Thulamela had the highest share of old debt (88.9%) and a qualified audit
   opinion in both 2024 and 2025. This does not show that one caused the other.
3. Polokwane had the highest total of unauthorised, irregular, fruitless and
   wasteful expenditure (R488.9 million), down from about R1.37 billion in 2024.

## What I learned

The first file I downloaded was cut off, so I wrote a script to get the data
from the API. I also found that adding every row counted money twice, so my
cleaning script keeps only the total rows.

## Data source

National Treasury, Municipal Money: https://municipaldata.treasury.gov.za

## Tools

Python, pandas, MySQL, Tableau Public and Git

## How to run

    pip install pandas mysql-connector-python
    python fetch_debtors.py
    python clean_debtors.py
    python fetch_audits.py
    python fetch_spending.py
    python load_mysql.py
    python export_tableau.py
