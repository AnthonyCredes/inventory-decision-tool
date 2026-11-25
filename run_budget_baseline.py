from pathlib import Path
import math
import pandas as pd
import argparse

from retail_data import load_retail, prepare_daily_sales
from budget_simulation import simulate_budget_inventory, summarize_policy
from purchasing import allocate_purchases, allocate_cheaper_first

def main(scenario):
    project_folder = Path(__file__).parent
    retail = load_retail(project_folder)

    learning_start = pd.Timestamp("2011-01-01")
    learning_end = pd.Timestamp("2011-07-01")
    output_folder = project_folder / "data" / "working"
    output_folder.mkdir(parents=True, exist_ok=True)

    if scenario == "july":
        evaluation_start = pd.Timestamp("2011-07-01")
        evaluation_end = pd.Timestamp("2011-08-01")
        budget_options = [200, 300, 400]
        delay_options = [0, 1, 2]
        output_path = output_folder / "july_budget_evaluation.csv"

    elif scenario == "august":
        evaluation_start = pd.Timestamp("2011-08-01")
        evaluation_end = pd.Timestamp("2011-09-01")
        budget_options = [300]
        delay_options = [1]
        output_path = output_folder / "august_budget_evaluation.csv"
    

    


    product_codes = {"A": "85099B", "B": "21212"}
    targets = {}
    evaluation_sales = {}

    for product, code in product_codes.items():
        learning_sales = prepare_daily_sales(
            retail, code, learning_start, learning_end
        )
        evaluation_sales[product] = prepare_daily_sales(
            retail, code, evaluation_start, evaluation_end
        )

        targets[product] = math.ceil(learning_sales.mean() * 2)

    assert evaluation_sales["A"].index.equals(evaluation_sales["B"].index)

    daily_demands = []

    for date in evaluation_sales["A"].index:
        daily_demands.append({
            "A" : int(evaluation_sales["A"].loc[date]),
            "B" : int(evaluation_sales["B"].loc[date])
        })

    print("Product mapping:", product_codes)
    print("Two-day targets:", targets)
    print(f"{scenario.title()} evaluation days:", len(daily_demands))
    print("First three days:", daily_demands[:3])

    # Hypothetical operating settings, not retailer observations.
    starting_stock = {"A": 100, "B": 100}

    policies = {
        "optimized_purchasing" : allocate_purchases,
        "cheaper_first" : allocate_cheaper_first
    }

    comparison_rows = []

    for daily_budget in budget_options:
        for delay in delay_options:
            for policy_name, policy_function in policies.items():
                results = simulate_budget_inventory(
                    daily_demands,
                    purchasing_policy=policy_function,
                    starting_stock=starting_stock,
                    targets=targets,
                    daily_budget=daily_budget,
                    lead_time_days=delay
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
                    received_units = 0
                    fulfilled_units = 0

                    for result in results:
                        received_units += result["received"][product]
                        fulfilled_units += result["fulfilled"][product]

                    assert (
                        starting_stock[product]
                        + received_units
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
                summary["daily_budget"] = daily_budget
                summary["lead_time_days"] = delay
                comparison_rows.append(summary)

    comparison = pd.DataFrame(comparison_rows).set_index(
        ["daily_budget", "lead_time_days", "policy"]
    )

    assert len(comparison) == len(budget_options) * len(delay_options) * len(policies)
    assert comparison.index.is_unique
        


    comparison.to_csv(output_path)

    print("\nReal-sales scenario comparison:")
    print(comparison[["total_spend", "total_shortage", "weighted_shortage"]].to_string())
    print(f"Saved to: {output_path}")




if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare inventory purchasing policies.")
    parser.add_argument("--scenario", choices=["july", "august"], required=True)
    args = parser.parse_args()
    main(args.scenario)