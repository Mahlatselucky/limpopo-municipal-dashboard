import json
from urllib.parse import urlencode
from urllib.request import urlopen
import pandas as pd

URL = "https://municipaldata.treasury.gov.za/api/cubes/audit_opinions/facts"
codes = ["LIM354", "LIM333", "LIM344", "LIM343", "LIM367", "LIM362"]
cut = "demarcation.code:" + ";".join(f'"{c}"' for c in codes)

with urlopen(f"{URL}?{urlencode({'cut': cut, 'pagesize': 1000})}", timeout=60) as r:
    df = pd.DataFrame(json.load(r)["data"])

df.to_csv("data/raw/audit_opinions.csv", index=False)
recent = df[df["financial_year_end.year"] >= 2023]
cols = ["demarcation.label", "financial_year_end.year", "opinion.label"]
print(recent[cols].sort_values(cols[:2]).to_string(index=False))
