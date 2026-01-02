# Takes data from a CSV file and stores it into a SQLite database table.
import pandas as pd
import sqlite3

df = pd.read_csv("data.csv")
conn = sqlite3.connect("store.db")
df.to_sql("queries", conn, if_exists="replace", index=False)

print("d")
