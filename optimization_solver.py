import pulp


model = pulp.LpProblem("Purchasing", pulp.LpMaximize)

units_a = model.add_variable(
    "units_a", lowBound=0, upBound=4, cat="Integer"
)

units_b = model.add_variable(
    "units_b", lowBound=0, upBound=6, cat="Integer"
)

model += 5 * units_a + units_b
model += 3 * units_a + 2 * units_b <= 12
model += units_b >= 2

solution = model.solve(pulp.COIN_CMD(msg=False))

print("Status:", solution.status_str)

if solution.status_str == "Optimal":
    print("Units of A:", pulp.value(units_a))
    print("Units of B:", pulp.value(units_b))
    print("Priority score:", pulp.value(model.objective))

