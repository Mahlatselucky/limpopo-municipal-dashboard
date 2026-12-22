from pathlib import Path
import pandas as pd

df = pd.read_csv("data/raw/aged_debtors_2025.csv")

# keep total rows only, so nothing is counted twice
df = df[df["customer_group.code"].isna()
        & (df["item.return_form_structure"] == "line_item")].copy()

# two separate views of the same debt: never add them together
df.loc[df["item.code"].between(1200, 1900), "view"] = "income_source"
df.loc[df["item.code"].between(2200, 2500), "view"] = "customer_group"

ages = {"l30_amount.sum": "days_0_30", "l60_amount.sum": "days_31_60",
        "l90_amount.sum": "days_61_90", "l120_amount.sum": "days_91_120",
        "l150_amount.sum": "days_121_150", "l180_amount.sum": "days_151_180",
        "l1_amount.sum": "days_181_365", "g1_amount.sum": "over_1_year"}
names = {"demarcation.code": "code", "demarcation.label": "municipality",
         "financial_year_end.year": "year", "item.label": "item",
         "total_amount.sum": "total", **ages}

clean = df.rename(columns=names)[["view", *names.values()]]

gap = (clean[list(ages.values())].sum(axis=1) - clean["total"]).abs()
print("Rows where ages do not add up to total:", (gap > 1).sum())

Path("data/processed").mkdir(exist_ok=True)
clean.to_csv("data/processed/debtors_clean.csv", index=False)
print(clean.groupby(["municipality", "view"])["total"].sum())
