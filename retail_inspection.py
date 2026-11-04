from pathlib import Path
import pandas as pd

raw_folder = Path(__file__).parent / "data" / "raw"
data_path = raw_folder / "Online Retail.xlsx"
cache_path = raw_folder / "online_retail_cache.pkl"

if cache_path.exists():
    print("Loading cached data...")
    retail = pd.read_pickle(cache_path)
else:
    print("Loading Excel workbook...")
    retail = pd.read_excel(
        data_path,
        engine = "openpyxl",
        dtype={"InvoiceNo": "string", "StockCode" : "string"}
    )
    retail.to_pickle(cache_path)

print("Loading workbook...")

print("Rows and columns:", retail.shape)
print(retail.head().to_string(index=False))
print(retail.dtypes)
print(retail.isna().sum())

print("Earliest invoice:", retail["InvoiceDate"].min())
print("Latest invoice:", retail["InvoiceDate"].max())
print("Negative quantities:", (retail["Quantity"] < 0).sum())
print("Zero quantities:", (retail["Quantity"] == 0).sum())
print("Nonpositive prices:", (retail["UnitPrice"] <= 0).sum())

negative_quantity_rows = retail[retail["Quantity"] < 0]
nonpositive_price_rows = retail[retail["UnitPrice"] <= 0]
print("\nNegative-quantity examples: ")
print(negative_quantity_rows.head().to_string(index=False))

print("\nNonpositive-price examples:")
print(nonpositive_price_rows.head().to_string(index=False))

learning_start = pd.Timestamp("2011-01-01")
evaluation_start = pd.Timestamp("2011-07-01")
evaluation_end = pd.Timestamp("2011-08-01")

learning_records = retail[
    (retail["InvoiceDate"] >= learning_start)
    & (retail["InvoiceDate"] < evaluation_start)
].copy()

print("Learning-period rows:", len(learning_records))

evaluation_records = retail[
    (retail["InvoiceDate"] >= evaluation_start)
    & (retail["InvoiceDate"] < evaluation_end)
].copy()

print("Evaluation-period rows:", len(evaluation_records))

learning_sales = learning_records.copy()

selection_rules = [
    (
        "Cancellation invoices",
        ~learning_sales["InvoiceNo"].str.upper().str.startswith("C", na=False)
    ),
    ("Nonpositive quantities", learning_sales["Quantity"] > 0),
    ("Nonpositive prices", learning_sales["UnitPrice"] > 0),
]

for reason, keep_rows in selection_rules:
    before_count = len(learning_sales)
    learning_sales = learning_sales.loc[keep_rows].copy()
    removed_count = before_count - len(learning_sales)

    print(f"{reason}: removed {removed_count} additional rows")

print("Learning sales remaining:", len(learning_sales))

product_summary = learning_sales.groupby("StockCode").agg(
    description=("Description", "first"),
    total_units=("Quantity", "sum"),
    transaction_rows=("Quantity", "size"),
    first_sale=("InvoiceDate", "min"),
    last_sale=("InvoiceDate", "max")
)

ranked_products = product_summary.sort_values(
    "total_units", ascending=False
)

print(ranked_products.head(10).to_string())

jar_sales = learning_sales[
    learning_sales["StockCode"] == "23166"    
]

jar_largest_sales = jar_sales.sort_values(
    "Quantity", ascending=False
)

print(jar_largest_sales.head(5).to_string(index=False))

jar_customer_records = learning_records[
    (learning_records["StockCode"] == "23166")
    & (learning_records["CustomerID"] == 12346)
]

print(jar_customer_records.to_string(index=False))

candidate_codes = ["85099B", "85123A"]

candidate_learning_sales = learning_sales[
    learning_sales["StockCode"].isin(candidate_codes)
].copy()

working_folder = Path(__file__).parent / "data" / "working"
working_folder.mkdir(parents=True, exist_ok=True)

candidate_learning_sales.to_csv(
    working_folder / "candidate_learning_sales.csv",
    index=False
)

print("Candidate learning rows saved:", len(candidate_learning_sales))