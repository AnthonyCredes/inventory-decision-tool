from pathlib import Path
import pandas as pd

data_path = Path(__file__).parent / "data" / "raw" / "Online Retail.xlsx"

print("Loading workbook...")

retail = pd.read_excel(
    data_path,
    engine = "openpyxl",
    dtype={"InvoiceNo": "string", "StockCode" : "string"}
)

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
