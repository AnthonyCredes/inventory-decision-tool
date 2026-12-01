from pathlib import Path
import pandas as pd

def load_retail(project_folder):
    """Load original retail records, using a local cache when available."""
    raw_folder = Path(project_folder) / "data" / "raw"
    data_path = raw_folder / "Online Retail.xlsx"
    cache_path = raw_folder / "online_retail_cache.pkl"

    if cache_path.exists():
        print("Loading cached data...")
        return pd.read_pickle(cache_path)

    print("Loading Excel workbook...")
    retail = pd.read_excel(
        data_path,
        engine="openpyxl",
        dtype={"InvoiceNo": "string", "StockCode": "string"}
    )
    retail.to_pickle(cache_path)

    return retail

def prepare_daily_sales(retail, product_code, start_date, end_date):
    """Return daily recorded positive sales for a product in [start, end)."""
    time_start = start_date
    time_end = end_date

    
    learning_records = retail[
        (retail["StockCode"] == product_code)
        & (retail["InvoiceDate"] >= time_start)
        & (retail["InvoiceDate"] < time_end)
    ].copy()

    print(f"Operating within timespan {time_start} to {time_end}")

    selection_rules = [
        (
            "Cancellation invoices",
            ~learning_records["InvoiceNo"].str.upper().str.startswith("C", na=False)
        ),
        ("Nonpositive Quantities", learning_records["Quantity"] > 0),
        ("Nonpositive Prices", learning_records["UnitPrice"] > 0)        
    ]

    for reason, keep_rows in selection_rules:
        before_count = len(learning_records)
        learning_records = learning_records.loc[keep_rows].copy()
        removed_count = before_count - len(learning_records)
        print(f"{reason}: removed {removed_count} additional rows")

    print("Selected sales rows remaining:", len(learning_records))

    learning_records["date"] = (
        learning_records["InvoiceDate"].dt.normalize()
    )

    daily_sales = learning_records.groupby("date")["Quantity"].sum()

    calendar_days = pd.date_range(
        start=time_start,
        end=time_end,
        freq="D",
        inclusive="left"
    )

    return daily_sales.reindex(calendar_days, fill_value=0)


