import pandas as pd
from budget_simulation import simulate_budget_inventory

results = simulate_budget_inventory(
    [
        {"A" : 2, "B" : 4},
        {"A" : 3, "B" : 2},
        {"A" : 1, "B" : 5}
    ],
    lead_time_days = 1
)

print(pd.DataFrame(results).T.to_string())

assert results[0]["received"] == {"A": 0, "B": 0}
assert results[0]["fulfilled"] == {"A": 1, "B": 2}
assert results[0]["shortages"] == {"A": 1, "B": 2}
assert results[0]["closing_stock"] == {"A": 0, "B": 0}

assert results[1]["received"] == results[0]["purchases"]
assert results[2]["received"] == results[1]["purchases"]

for result in results:

    for product in ["A", "B"]:

        assert(
            result["opening_stock"][product]
            + result["received"][product]
            == result["fulfilled"][product]
            + result["closing_stock"][product]
        )

print("One-day delivery timing checks passed.")

delay_two = simulate_budget_inventory(
    daily_demand=[{"A": 0, "B" : 0} for _ in range(3)],
    starting_stock = {"A" : 0, "B" : 0},
    targets = {"A" : 1, "B" : 0},
    daily_budget=12,
    lead_time_days=2
)

assert (delay_two[0]["purchases"]["A"] == 1) and (delay_two[0]["received"]["A"] == 0)
assert (delay_two[1]["purchases"]["A"] == 0) and (delay_two[1]["on_order"]["A"] >= 1) and (delay_two[1]["received"]["A"] == 0)
assert (delay_two[2]["received"]["A"] == 1) and (delay_two[2]["closing_stock"]["A"] == 1)
print("Two-day delivery timing checks passed.")