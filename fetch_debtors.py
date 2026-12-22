import json
from urllib.parse import urlencode
from urllib.request import urlopen
import pandas as pd

URL = "https://municipaldata.treasury.gov.za/api/cubes/aged_debtor_v2/aggregate"
codes = ["LIM354", "LIM333", "LIM344", "LIM343", "LIM367", "LIM362"]
drilldown = ["demarcation.code", "demarcation.label", "item.code", "item.label",
             "item.return_form_structure", "customer_group.code",
             "financial_year_end.year"]
cut = ["financial_year_end.year:2025", "financial_period.period:2025",
       'amount_type.code:"AUDA"',
       "demarcation.code:" + ";".join(f'"{c}"' for c in codes)]

rows, page = [], 1
while True:
    query = urlencode({"drilldown": "|".join(drilldown), "cut": "|".join(cut),
                       "page": page, "pagesize": 5000})
    with urlopen(f"{URL}?{query}", timeout=60) as response:
        result = json.load(response)
    rows += result["cells"]
    print("Fetched", len(rows), "of", result["total_cell_count"])
    if not result["cells"] or len(rows) >= result["total_cell_count"]:
        break
    page += 1

pd.DataFrame(rows).to_csv("data/raw/aged_debtors_2025.csv", index=False)
