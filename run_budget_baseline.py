from pathlib import Path
import math
import pandas as pd

from retail_data import load_retail, prepare_daily_sales
from budget_simulation import simulate_budget_inventory, summarize_policy
from purchasing import allocate_purchases, allocate_cheaper_first

def main():
    project_folder = Path(__file__).parent
    retail = load_retail(project_folder)

    learning_start = pd.Timestamp("2011-01-01")
    development_start = pd.Timestamp("2011-07-01")
    development_end = pd.Timestamp("2011-08-01")

    product_codes = {"A": "85099B", "B": "21212"}
    targets = {}
    july_sales = {}

    for product, code in product_codes.items():
        learning_sales = prepare_daily_sales(
            retail, code, learning_start, development_start
        )
        july_sales[product] = prepare_daily_sales(
            retail, code, development_start, development_end
        )

        targets[product] = math.ceil(learning_sales.mean() * 2)

    assert july_sales["A"].index.equals(july_sales["B"].index)

    daily_demands = []

    for date in july_sales["A"].index:
        daily_demands.append({
            "A" : int(july_sales["A"].loc[date]),
            "B" : int(july_sales["B"].loc[date])
        })

    print("Product mapping:", product_codes)
    print("Two-day targets:", targets)
    print("Development days:", len(daily_demands))
    print("First three days:", daily_demands[:3])

    # Hypothetical operating settings, not retailer observations.
    starting_stock = {"A": 100, "B": 100}
    daily_budget = 300

    policies = {
        "optimized_purchasing" : allocate_purchases,
        "cheaper_first" : allocate_cheaper_first
    }

    comparison_rows = []

    for policy_name, policy_function in policies.items():
        results = simulate_budget_inventory(
            daily_demands,
            purchasing_policy=policy_function,
            starting_stock=starting_stock,
            targets=targets,
            daily_budget=daily_budget,
            lead_time_days=1
        )

        assert len(results) == len(daily_demands)

        for result in results:
            assert 0 <= result["spend"] <= daily_budget

            for product in product_codes:
                assert (
                    result["opening_stock"][product]
                    + result["received"][product]
                    == result["fulfilled"][product]
                    + result["closing_stock"][product]
                )
                assert (
                    result["demand"][product]
                    == result["fulfilled"][product]
                    + result["shortages"][product]
                )

        for product in product_codes:
            purchased_units = 0
            fulfilled_units = 0

            for result in results:
                purchased_units += result["received"][product]
                fulfilled_units += result["fulfilled"][product]

            assert (
                starting_stock[product]
                + purchased_units
                - fulfilled_units
                == results[-1]["closing_stock"][product]
            )


        for product in product_codes:
            purchased_units = 0
            received_units = 0

            for result in results:
                purchased_units += result["purchases"][product]
                received_units += result["received"][product]

            assert (
                purchased_units
                == received_units + results[-1]["on_order"][product]
            )

        summary = summarize_policy(results)
        summary["policy"] = policy_name
        comparison_rows.append(summary)

    comparison = pd.DataFrame(comparison_rows).set_index("policy")
        
    output_folder = project_folder / "data" / "working"
    output_folder.mkdir(parents=True, exist_ok=True)
    output_path = output_folder / "real_budget_policy_comparison_delay1.csv"

    comparison.to_csv(output_path)

    print("\nReal-sales scenario comparison:")
    print(comparison.T.to_string())
    print(f"Saved to: {output_path}")




if __name__ == "__main__":
    main()