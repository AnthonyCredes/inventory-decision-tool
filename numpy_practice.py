import numpy as np

daily_demand = np.array([3, 5, 2])

print("Daily demand:", daily_demand)
print("Total demand:", daily_demand.sum())
print("Average daily demand", daily_demand.mean())

higher_demand = daily_demand * 2
print("Doubled demand scenario:", higher_demand)

two_more_units_each_day = daily_demand + 2
print("With two more units each day:", two_more_units_each_day)

available_stock = np.array([4, 4, 4])
stock_balance = available_stock - daily_demand
print("Stock minus demand:", stock_balance)

shortages = np.maximum(-stock_balance, 0)
print("Shortages:", shortages)

total_shortages = shortages.sum()
print("Total shortages:", total_shortages)

remaining_stock_balances = np.maximum(stock_balance,0)
print("Remaining stock balances: ", remaining_stock_balances)

total_remaining_stock_balance = remaining_stock_balances.sum()
print("Remaining total stock balance: ", total_remaining_stock_balance)
