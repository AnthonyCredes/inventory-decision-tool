from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

sales_path = Path(__file__).parent / "sales_practice.csv"
sales = pd.read_csv(sales_path)
sales["date"] = pd.to_datetime(sales["date"], format="%Y-%m-%d")
print(sales)

sales["revenue"] = sales["units_sold"] * sales["unit_price"]
units_by_product = sales.groupby("name")["units_sold"].sum()
units_ranked_by_sales = units_by_product.sort_values(ascending=False)

print(units_ranked_by_sales)

revenue_by_product = sales.groupby("name")["revenue"].sum()
products_ranked_by_revenue = revenue_by_product.sort_values(ascending=False)
print(products_ranked_by_revenue)

revenue_by_day = sales.groupby("date")["revenue"].sum()
dates_ranked_by_revenue = revenue_by_day.sort_values(ascending=False)
print(dates_ranked_by_revenue)

total_revenue = sales["revenue"].sum()
assert revenue_by_product.sum() == total_revenue
assert revenue_by_day.sum() == total_revenue

notebook_sales = sales[sales["name"] == "Notebook"]
print(notebook_sales)

sales_at_least_5 = sales[sales["units_sold"] >= 5]
print(sales_at_least_5)


notebook_sales_at_least_3 = sales[
    (sales["name"] == "Notebook") & (sales["units_sold"] >= 3)
]
print(notebook_sales_at_least_3)

pencil_sales_greater_than_10 = sales[
    (sales["name"] == "Pencil") & (sales["revenue"] > 10)
]
print(pencil_sales_greater_than_10)


print(sales.head())
print(sales.dtypes)
print(sales.isna().sum())


fig, ax = plt.subplots()

ax.bar(units_by_product.index, units_by_product.values)
ax.set_title("Unit sales by product - practice data")
ax.set_xlabel("Product")
ax.set_ylabel("Units Sold")

fig.tight_layout()

fig_daily, ax_daily = plt.subplots()

ax_daily.plot(
    revenue_by_day.index,
    revenue_by_day.values,
    marker="o"
)

ax_daily.set_title("Daily revenue - practice data")
ax_daily.set_xlabel("Date")
ax_daily.set_ylabel("Revenue($)")
ax_daily.set_ylim(bottom=0)

fig_daily.autofmt_xdate()
fig_daily.tight_layout()

plt.show()
