budget = 12
best_score = -1
best_order = None

product_A_cost = 3
product_B_cost = 2

for units_a in range(5):

    a_cost = product_A_cost * units_a

    for units_b in range(7):
        b_cost = product_B_cost * units_b

        if a_cost + b_cost > budget: continue

        else: 
            score = (5*units_a) + units_b
            if score > best_score:
                best_score = score
                best_order = {"A": units_a, "B": units_b}


print("Best order:", best_order)
print("Best score:", best_score)
