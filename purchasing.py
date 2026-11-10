import pulp

def allocate_purchases(budget, gap_a, gap_b):
    """Choose whole-unit purchases within a shared budget."""

    model = pulp.LpProblem("Purchasing", pulp.LpMaximize)

    units_a = model.add_variable(
        "units_a", lowBound=0, upBound=gap_a, cat="Integer"
    )

    units_b = model.add_variable(
        "units_b", lowBound=0, upBound=gap_b, cat="Integer"
    )

    model += 5 * units_a + units_b
    model += 3 * units_a + 2 * units_b <= budget

    solution = model.solve(pulp.COIN_CMD(msg=False))

    if solution.status_str != "Optimal":
        raise RuntimeError(
            f"Purchasing optimization failed: {solution.status_str}"
        )

    return {
        "A": int(round(pulp.value(units_a))),
        "B": int(round(pulp.value(units_b)))
    }

if __name__ == "__main__":
    print(allocate_purchases(budget=12, gap_a=4, gap_b=6))
    print(allocate_purchases(budget=12, gap_a=1, gap_b=6))

