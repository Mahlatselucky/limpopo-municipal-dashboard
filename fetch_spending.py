import json
from urllib.parse import urlencode
from urllib.request import urlopen
import pandas as pd

URL = "https://municipaldata.treasury.gov.za/api/cubes/uifwexp/aggregate"
codes = ["LIM354", "LIM333", "LIM344", "LIM343", "LIM367", "LIM362"]
query = urlencode({
    "drilldown": "demarcation.label|financial_year_end.year|item.label",
    "cut": "demarcation.code:" + ";".join(f'"{c}"' for c in codes),
    "pagesize": 5000})

with urlopen(f"{URL}?{query}", timeout=60) as r:
    df = pd.DataFrame(json.load(r)["cells"])

df.to_csv("data/raw/uifw_spending.csv", index=False)
recent = df[df["financial_year_end.year"] >= 2023]
print(recent.pivot_table(index=["demarcation.label", "item.label"],
      columns="financial_year_end.year", values="amount.sum").to_string())
