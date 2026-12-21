import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("clean_sales.csv", parse_dates=["order_date"])

# Chart 1: profit by sub-category
profit = df.groupby("sub_category")["profit"].sum().sort_values()
profit.plot(kind="barh", title="Profit by Sub-Category")
plt.tight_layout()
plt.savefig("profit_by_subcategory.png")
plt.close()

# Chart 2: monthly sales
monthly = df.groupby(df["order_date"].dt.to_period("M"))["sales"].sum()
monthly.plot(title="Monthly Sales")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.close()

print("Charts saved!")