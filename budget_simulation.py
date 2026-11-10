from purchasing import allocate_purchases
from PythonCodingFunIG import calculate_order


def simulate_budget_inventory(daily_demand):
    stock = {"A": 1, "B": 2}
    targets = {"A": 4, "B": 6}
    daily_budget = 12
    results = []

    for day, demand in enumerate(daily_demand, start=1):
        opening_stock = stock.copy()

        gap_a = calculate_order(stock["A"], targets["A"])
        gap_b = calculate_order(stock["B"], targets["B"])
        purchases = allocate_purchases(daily_budget, gap_a, gap_b)

        print("Day number, gaps, and purchases:", day, gap_a, gap_b, purchases)

        fulfilled = {}
        shortages = {}

        for product in stock:
            stock[product] += purchases[product]
            fulfilled[product] = min(stock[product], demand[product])
            shortages[product] = demand[product] - fulfilled[product]
            stock[product] -= fulfilled[product]
            

        print("Fulfilled:", fulfilled)
        print("Shortages:", shortages)  
        print("Closing stock:", stock)



if __name__ == "__main__":
    daily_demands = [
        {"A" : 2, "B" : 4},
        {"A": 3, "B": 2},
        {"A": 1, "B": 5}
    ]

    simulate_budget_inventory(daily_demands)