from pathlib import Path
import pandas as pd

sales_path = Path(__file__).parent / "sales_messy.csv"
sales = pd.read_csv(sales_path)

#initial data print
print(sales)
print(sales.dtypes)
print(sales.isna().sum())
print(sales["name"].unique())
print(sales.duplicated())

#finding and shaping bad data
cleaned_sales = sales.copy()
cleaned_sales["name"] = cleaned_sales["name"].str.strip().str.casefold()
print(cleaned_sales["name"].unique())

duplicate_rows = cleaned_sales[
    cleaned_sales.duplicated(keep=False)
]
print(duplicate_rows)

cleaned_sales = cleaned_sales.drop_duplicates()
print(f"Rows remaining: {len(cleaned_sales)}")

missing_quantity_rows = cleaned_sales[
    cleaned_sales["units_sold"].isna()
]
print(missing_quantity_rows)

sales_needing_review = cleaned_sales[
    cleaned_sales["units_sold"].isna()
].copy()

sales_ready_for_analysis = cleaned_sales[
    cleaned_sales["units_sold"].notna()
].copy()

#output data and structure for interpretation
assert len(sales_needing_review) + len(sales_ready_for_analysis) == len(cleaned_sales)
print(f"{len(sales_needing_review)} sales needing review...")
print(f"{len(sales_ready_for_analysis)} sales ready for analysis!")


sales_ready_for_analysis["revenue"] = (
    sales_ready_for_analysis["units_sold"] 
    * sales_ready_for_analysis["unit_price"]
)
known_revenue = sales_ready_for_analysis["revenue"].sum()
print(f"{known_revenue:.2f} revenue from records with known quantities")

ready_path = Path(__file__).parent / "sales_cleaned.csv"
review_path = Path(__file__).parent / "sales_needing_review.csv"

sales_ready_for_analysis.to_csv(ready_path, index=False)
sales_needing_review.to_csv(review_path, index=False)
