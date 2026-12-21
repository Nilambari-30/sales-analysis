import pandas as pd

df = pd.read_csv("sales.csv", encoding="latin1")

df.columns = df.columns.str.lower().str.replace(" ", "_").str.replace("-", "_")

df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
df["ship_date"] = pd.to_datetime(df["ship_date"], format="%m/%d/%Y")

df.to_csv("clean_sales.csv", index=False)
df.info()