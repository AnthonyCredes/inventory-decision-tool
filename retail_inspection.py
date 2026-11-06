from pathlib import Path
from PythonCodingFunIG import calculate_order
from inventory_simulation import simulate_inventory
from retail_data import load_retail, prepare_daily_sales
import pandas as pd
import math

project_folder = Path(__file__).parent
retail = load_retail(project_folder)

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


for product_code in candidate_codes:
    product_sales = learning_sales[
        learning_sales["StockCode"] == product_code
    ]

    total_units = product_sales["Quantity"].sum()
    largest_quantity = product_sales["Quantity"].max()
    largest_share = largest_quantity / total_units

    print(f"\nProduct: {product_code}")
    print(f"Total recorded positive units: {total_units}")
    print(f"Largest single row: {largest_quantity}")
    print(f"Share from largest row: {largest_share:.1%}")

    print(
        product_sales.sort_values("Quantity", ascending=False)
        .head(3)
        .to_string(index=False)
    )

for product_code in candidate_codes:
    negative_records = learning_records[
        (learning_records["StockCode"] == product_code)
        & (learning_records["Quantity"] < 0)        
    ]

    print(f"\nNegative records for {product_code}: ")
    print("Row count:", len(negative_records))
    print("Recorded negative units:", negative_records["Quantity"].sum())

    print(
        negative_records.sort_values("Quantity")
        .head(3)
        .to_string(index=False)
    )

customer_product_history = learning_records[
    (learning_records["StockCode"] == "85123A")
    & (learning_records["CustomerID"] == 15749)
].sort_values("InvoiceDate")

print(customer_product_history.to_string(index=False))


bag_sales = learning_sales[
    learning_sales["StockCode"] == "85099B"
].copy()

bag_sales["date"] = bag_sales["InvoiceDate"].dt.normalize()

daily_bag_sales = bag_sales.groupby("date")["Quantity"].sum()
learning_days = pd.date_range(
    start=learning_start,
    end=evaluation_start,
    freq="D",
    inclusive="left"
)

daily_bag_sales = daily_bag_sales.reindex(learning_days, fill_value=0)
average_daily_sales = daily_bag_sales.mean()

print("Learning calendar days:", len(daily_bag_sales))
print("Total recorded positive units:", daily_bag_sales.sum())
print(f"Average daily recorded sales: {average_daily_sales:.2f}")

coverage_days = 7
average_weekly_sales = average_daily_sales * coverage_days
target_stock = math.ceil(average_weekly_sales)
print("Seven-day stock target:", target_stock)

current_stock = 900
recommended_order_units = calculate_order(current_stock, target_stock)
print("Suggested order for stock to reach target:", recommended_order_units)

july_bag_sales = evaluation_records[
    (evaluation_records["StockCode"] == "85099B")
    & (~evaluation_records["InvoiceNo"].str.upper().str.startswith("C", na=False))
    & (evaluation_records["Quantity"] > 0)
    & (evaluation_records["UnitPrice"] > 0)
].copy()

july_bag_sales["date"] = july_bag_sales["InvoiceDate"].dt.normalize()

evaluation_days = pd.date_range(
    start=evaluation_start,
    end=evaluation_end,
    freq="D",
    inclusive="left"
)

daily_july_sales = (
    july_bag_sales.groupby("date")["Quantity"].sum()
    .reindex(evaluation_days, fill_value=0)
)

july_results = simulate_inventory(
    daily_july_sales,
    starting_stock=300,
    target_stock=target_stock
)

july_report = pd.DataFrame(july_results, index=evaluation_days)
july_report.index.name = "date"

assert july_report["closing_stock"].iloc[-1] == (
    july_report["opening_stock"].iloc[0]
    + july_report["ordered_units"].sum() 
    - july_report["fulfilled"].sum()
)

print(july_report.to_string())

print("\nJuly simulation summary")
print("Total simulated demand:", july_report["demand"].sum())
print("Total fulfilled:", july_report["fulfilled"].sum())
print("Total shortage:", july_report["shortage"].sum())
print("Total ordered:", july_report["ordered_units"].sum())

print(
    f"Average end-of-day stock: "
    f"{july_report['closing_stock'].mean():.2f}"
)

coverage_options = [1, 2, 7]
policy_comparisons = []

for coverage_days in coverage_options:
    policy_target = math.ceil(average_daily_sales * coverage_days)
    
    policy_results = simulate_inventory(
        daily_july_sales,
        starting_stock=300,
        target_stock=policy_target
    )

    policy_report = pd.DataFrame(policy_results)

    policy_summary = {
        "coverage_days" : coverage_days,
        "target_stock" : policy_target,
        "total_shortage" : policy_report["shortage"].sum(),
        "total_fulfilled" : policy_report["fulfilled"].sum(),
        "average_closing_stock" : policy_report["closing_stock"].mean(),
        "fulfillment_rate" : (
            policy_report["fulfilled"].sum()
            / policy_report["demand"].sum()
         )
    }

    policy_comparisons.append(policy_summary)

comparison_table = pd.DataFrame(policy_comparisons)
print(comparison_table.to_string(index=False))

comparison_path = working_folder / "policy_comparison.csv"
comparison_table.to_csv(comparison_path, index=False)

print(f"Policy comparison saved to: {comparison_path}")

prepared_learning_sales = prepare_daily_sales(
    retail, "85099B", learning_start, evaluation_start
)

prepared_july_sales = prepare_daily_sales(
    retail, "85099B", evaluation_start, evaluation_end
)

prepared_learning_sales.index.name = daily_bag_sales.index.name
prepared_july_sales.index.name = daily_july_sales.index.name

pd.testing.assert_series_equal(
    prepared_learning_sales, daily_bag_sales
)

pd.testing.assert_series_equal(
    prepared_july_sales, daily_july_sales
)

print("Daily_sales refactor matches both or original series.")
