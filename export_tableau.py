from getpass import getpass
from pathlib import Path
import mysql.connector
import pandas as pd

db = mysql.connector.connect(host="localhost", user="root",
                             database="municipal_finance",
                             password=getpass("MySQL root password: "))
cur = db.cursor()
Path("data/tableau").mkdir(exist_ok=True)

for table in ["debtors", "audit_opinions", "spending"]:
    cur.execute(f"""SELECT m.name AS municipality, t.*
                    FROM {table} t JOIN municipalities m ON m.code = t.code""")
    df = pd.DataFrame(cur.fetchall(), columns=cur.column_names)
    df.to_csv(f"data/tableau/{table}.csv", index=False)
    print(table, len(df), "rows")
