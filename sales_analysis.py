from pathlib import Path
import pandas as pd

sales_path = Path(__file__).parent / "sales_practice.csv"
sales = pd.read_csv(sales_path)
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
print(sales_greater_than_5)

