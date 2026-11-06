from pathlib import Path
import math
import pandas as pd

from retail_data import load_retail, prepare_daily_sales
from inventory_simulation import simulate_inventory

def main():
    project_folder = Path(__file__).parent
    retail = load_retail(project_folder)

    learning_start = pd.Timestamp("2011-01-01")
    development_start = pd.Timestamp("2011-07-01")
    development_end = pd.Timestamp("2011-08-01")

    daily_learning_sales = prepare_daily_sales(
        retail, "85099B", learning_start, development_start
    )
    daily_july_sales = prepare_daily_sales(
        retail, "85099B", development_start, development_end
    )

    average_daily_sales = daily_learning_sales.mean()
    working_folder = project_folder / "data" / "working"
    working_folder.mkdir(parents=True, exist_ok=True)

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




if __name__ == "__main__":
    main()
