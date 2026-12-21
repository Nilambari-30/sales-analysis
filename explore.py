import pandas as pd
df = pd.read_csv("sales.csv",encoding="latin1")
print(df.head())

df.info()
print("Missing values:")
print(df.isnull().sum())
print("Duplicate rows:",df.duplicated().sum())