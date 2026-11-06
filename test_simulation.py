from inventory_simulation import simulate_inventory



results = simulate_inventory([3, 12, 2], 10, 10)

assert [day["ordered_units"] for day in results] == [0, 3, 10]
assert [day["fulfilled"] for day in results] == [3, 10, 2]
assert [day["shortage"] for day in results] == [0, 2, 0]
assert [day["closing_stock"] for day in results] == [7, 0, 8]

for day in results:
    assert (
        day["opening_stock"] + day["ordered_units"]
        == day["fulfilled"] + day["closing_stock"]
    )
    assert day["demand"] == day["fulfilled"] + day["shortage"]

print("Simulation tests passed.")


