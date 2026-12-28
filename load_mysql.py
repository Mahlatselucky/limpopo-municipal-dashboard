from getpass import getpass
from pathlib import Path
import mysql.connector
import pandas as pd

db = mysql.connector.connect(host="localhost", user="root",
                             password=getpass("MySQL root password: "))
cur = db.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS municipal_finance")
cur.execute("USE municipal_finance")
for statement in Path("schema.sql").read_text().split(";"):
    if statement.strip():
        cur.execute(statement)

def load(table, df):
    df = df.astype(object).where(df.notna(), None)
    columns = ", ".join(df.columns)
    marks = ", ".join(["%s"] * len(df.columns))
    cur.executemany(f"INSERT INTO {table} ({columns}) VALUES ({marks})",
                    df.values.tolist())
    print(table, len(df), "rows")

debtors = pd.read_csv("data/processed/debtors_clean.csv")
towns = debtors[["code", "municipality"]].drop_duplicates()
codes = dict(zip(towns.municipality, towns.code))
load("municipalities", towns.rename(columns={"municipality": "name"}))
load("debtors", debtors.drop(columns="municipality")
     .rename(columns={"view": "breakdown", "year": "fin_year"}))

names = {"financial_year_end.year": "fin_year", "opinion.label": "opinion",
         "item.label": "item", "amount.sum": "amount"}
for table, file, cols in [
        ("audit_opinions", "audit_opinions", ["fin_year", "opinion"]),
        ("spending", "uifw_spending", ["fin_year", "item", "amount"])]:
    df = pd.read_csv(f"data/raw/{file}.csv").rename(columns=names)
    df["code"] = df["demarcation.label"].map(codes)
    load(table, df[["code", *cols]])
db.commit()

cur.execute("""
  SELECT m.name, ROUND(SUM(d.over_1_year) / SUM(d.total) * 100, 1) AS pct
  FROM debtors d JOIN municipalities m ON m.code = d.code
  WHERE d.breakdown = 'income_source'
  GROUP BY m.name ORDER BY pct DESC""")
for name, pct in cur.fetchall():
    print(name, pct)
