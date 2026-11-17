from purchasing import allocate_purchases, allocate_cheaper_first
from PythonCodingFunIG import calculate_order
from pathlib import Path

import pandas as pd


def simulate_budget_inventory(
    daily_demand,
    purchasing_policy=allocate_purchases,
    starting_stock=None,
    targets=None,
    daily_budget=12,
    lead_time_days=0,
):
    if not isinstance(lead_time_days, int) or lead_time_days < 0:
        raise ValueError("Delivery delay must be a nonnegative integer.")

    if starting_stock is None:
        starting_stock = {"A": 1, "B": 2}

    if targets is None:
        targets = {"A": 4, "B": 6}

    stock = starting_stock.copy()
    on_order = {"A": 0, "B": 0}
    deliveries = {}
    results = []

    for day, demand in enumerate(daily_demand, start=1):
        opening_stock = stock.copy()

        # Receive previously scheduled deliveries.
        received = deliveries.pop(day, {"A": 0, "B": 0})

        for product in stock:
            stock[product] += received[product]
            on_order[product] -= received[product]

        # Include outstanding purchases when calculating stock gaps.
        gap_a = calculate_order(stock["A"] + on_order["A"], targets["A"])
        gap_b = calculate_order(stock["B"] + on_order["B"], targets["B"])
        purchases = purchasing_policy(daily_budget, gap_a, gap_b)

        if lead_time_days == 0:
            for product in stock:
                stock[product] += purchases[product]
                received[product] += purchases[product]
        else:
            arrival_day = day + lead_time_days
            deliveries[arrival_day] = purchases.copy()

            for product in stock:
                on_order[product] += purchases[product]

        fulfilled = {}
        shortages = {}

        for product in stock:
            fulfilled[product] = min(stock[product], demand[product])
            shortages[product] = demand[product] - fulfilled[product]
            stock[product] -= fulfilled[product]

        results.append({
            "day": day,
            "opening_stock": opening_stock,
            "purchases": purchases.copy(),
            "received": received.copy(),
            "on_order": on_order.copy(),
            "demand": demand.copy(),
            "fulfilled": fulfilled.copy(),
            "shortages": shortages.copy(),
            "closing_stock": stock.copy(),
            "spend": 3 * purchases["A"] + 2 * purchases["B"],
        })

    return results


def summarize_policy(results):
    total_spend = 0
    shortage_a = 0
    shortage_b = 0
    total_closing_a = 0
    total_closing_b = 0

    for result in results:
        total_spend += result["spend"]
        shortage_a += result["shortages"]["A"]
        shortage_b += result["shortages"]["B"]
        total_closing_a += result["closing_stock"]["A"]
        total_closing_b += result["closing_stock"]["B"]

    final_stock = results[-1]["closing_stock"]
    final_on_order = results[-1]["on_order"]

    return {
        "total_spend" : total_spend,
        "shortage_A" : shortage_a,
        "shortage_B" : shortage_b,
        "total_shortage" : shortage_a + shortage_b,
        "weighted_shortage" : 5 * shortage_a + shortage_b,
        "final_stock_A" : final_stock["A"],
        "final_stock_B" : final_stock["B"],
        "final_stock_value" : final_stock["A"] * 3 + final_stock["B"] * 2,
        "average_closing_A" : total_closing_a / len(results),
        "average_closing_B" : total_closing_b / len(results),
        "final_on_order_A" : final_on_order["A"],
        "final_on_order_B" : final_on_order["B"],
        "final_on_order_value" : (
            3 * final_on_order["A"] + 2 * final_on_order["B"]
        )
    }


if __name__ == "__main__":
    daily_demands = [
        {"A" : 2, "B" : 4},
        {"A": 3, "B": 2},
        {"A": 1, "B": 5}
    ]

    simulation_results = simulate_budget_inventory(daily_demands)
    print("Recorded days:", len(simulation_results))

    print("\nCHEAPER-FIRST POLICY")
    cheaper_results = simulate_budget_inventory(
        daily_demands,
        purchasing_policy=allocate_cheaper_first
    )

    for checked_results in [simulation_results, cheaper_results]:
        assert len(checked_results) == len(daily_demands)

        for result in checked_results:
            assert 0 <= result["spend"] <= 12

            for product in ["A", "B"]:
                assert (
                    result["opening_stock"][product]
                    + result["purchases"][product]
                    == result["fulfilled"][product]
                    + result["closing_stock"][product]
                )

                assert (
                    result["demand"][product]
                    == result["fulfilled"][product]
                    + result["shortages"][product]
                )

    print("Both policies passed budget and balance checks.")

    print("\nOptimized summary:", summarize_policy(simulation_results))
    print("Cheaper-first summar:", summarize_policy(cheaper_results))

    comparison = pd.DataFrame({
        "optimized_purchasing" : summarize_policy(simulation_results),
        "cheaper_first" : summarize_policy(cheaper_results)
        }).T

    comparison.index.name = "policy"

    output_folder = Path(__file__).parent / "data" / "working"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_path = output_folder / "budget_policy_comparison.csv"
    comparison.to_csv(output_path)

    print(comparison.T.to_string())
    print(f"Comparison saved to: {output_path}")