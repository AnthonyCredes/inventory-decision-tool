from PythonCodingFunIG import calculate_order

def simulate_inventory(daily_demand, starting_stock, target_stock):
    stock = starting_stock
    results = []

    for demand in daily_demand:
        opening_stock = stock
        ordered_units = calculate_order(stock, target_stock)
        stock += ordered_units

        fulfilled = min(stock, demand)
        shortage = demand - fulfilled
        stock = stock - fulfilled

        results.append({
            "opening_stock": opening_stock,
            "demand": demand,
            "fulfilled": fulfilled,
            "shortage": shortage,
            "closing_stock": stock,
            "ordered_units": ordered_units
        })

    return results

if __name__ == "__main__":
    example_results = simulate_inventory([3, 12, 2], 10, 10)

    print("Day | Opening | Demand | Fulfilled | Shortage | Closing | Ordered Units |")
    
    for day, result in enumerate(example_results, start=1):
        print(
            f"{day:>3} | "
            f"{result['opening_stock']:>7} | "
            f"{result['demand']:>6} | "
            f"{result['fulfilled']:>9} | "
            f"{result['shortage']:>8} | "
            f"{result['closing_stock']:>7} | "
            f"{result['ordered_units']:>13} | "
        )





