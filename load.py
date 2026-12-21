import pandas as pd
from getpass import getpass
from sqlalchemy import create_engine, URL

df = pd.read_csv("clean_sales.csv", parse_dates=["order_date", "ship_date"])

url = URL.create("mysql+pymysql", username="root",
                 password=getpass("MySQL password: "),
                 host="localhost", database="sales_db")

df.to_sql("sales", create_engine(url), if_exists="replace", index=False)
print("Data loaded!")