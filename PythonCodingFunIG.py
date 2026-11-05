
from pathlib import Path
import csv
import math

#------------------------------------------------------------------------------------------
def parse_stock(row, field_name):
    try:
        particular_stock = int(row[field_name])
    except ValueError as error:
        raise ValueError(
            f"{row['name']}: {field_name} must be a whole number; received {row[field_name]!r}."
        ) from error
    return particular_stock
#------------------------------------------------------------------------------------------
def parse_unit_cost(row):
    try:
        particular_cost = float(row["unit_cost"])
    except ValueError as error:
        raise ValueError(
            f"{row['name']}: unit cost must be a number; received {row["unit_cost"]!r}."
        ) from error
    return particular_cost
#------------------------------------------------------------------------------------------
def load_inventory(inventory_path):
    """load, convert, and validate inventory from a CSV file."""
    products = []
    with inventory_path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, skipinitialspace=True)

        required_columns =  ["name", "current_stock", "target_stock", "unit_cost"]
        actual_columns = reader.fieldnames or []

        for column in required_columns:
            if column not in actual_columns:
                raise ValueError(f"missing required column: {column}")

        for row in reader:
            # goes through each row in the CSV file and collects product info

            if None in row:
                raise ValueError(
                    f"CSV record ending at line {reader.line_num} has extra fields." 
                )

            if None in row.values():
                raise ValueError(
                    f"CSV record ending at line {reader.line_num} has missing fields."
                )


            current_stock = parse_stock(row, "current_stock")
            target_stock = parse_stock(row, "target_stock")
            unit_cost = parse_unit_cost(row)

            if not math.isfinite(unit_cost):
                raise ValueError(
                    f"{row['name']}: unit cost must be finite."
                )

            product = {
                "name" : row["name"],
                "current_stock" : current_stock,
                "target_stock" : target_stock,
                "unit_cost" : unit_cost
            }

            if product["unit_cost"] < 0:
               raise ValueError(f"{product['name']}'s unit cost cannot be negative.")
        
            if product["current_stock"] < 0:
               raise ValueError(f"{product['name']}'s current stock cannot be negative.")

            if product["target_stock"] < 0:
               raise ValueError(f"{product['name']}'s target stock cannot be negative.")


            products.append(product)

    return products

#------------------------------------------------------------------------------------------

def calculate_order(current_stock, target_stock):
    """Return units needed to reach target stock, or zero if already met."""
    return max(0, target_stock - current_stock)

#------------------------------------------------------------------------------------------

def export_recommendations(output_path, order_recommendations):
    """Returns recommendations into a CSV file."""
    with output_path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(
            file, 
            fieldnames=["name", "suggested_order", "order_cost"]
            )
        writer.writeheader()
        writer.writerows(order_recommendations)
    return

#------------------------------------------------------------------------------------------

def main():


    inventory_path = Path(__file__).parent / "inventory.csv"
    products = load_inventory(inventory_path)


    total_order_units = 0
    total_order_costs = 0

    total_budget = 15.75

    # Calculate suggested orders, total units, and total costs

    order_recommendations = []
    for product in products:
        suggested_order = calculate_order(product["current_stock"], product["target_stock"])
        if suggested_order > 0:
            print(f"Suggested Order for {product['name']}, {suggested_order} units")
            total_order_units += suggested_order
            total_order_costs += suggested_order * product["unit_cost"]
            calculated_recommendations = {
                "name" : product['name'],
                "suggested_order" : suggested_order,
                "order_cost" : suggested_order * product["unit_cost"]
            }
            order_recommendations.append(calculated_recommendations)


        else:
            print(f"No order needed for {product['name']}")


    output_path = Path(__file__).parent / "order_recommendations.csv"
    export_recommendations(output_path, order_recommendations)

    num_recommendations = len(order_recommendations)
    print(f"{num_recommendations} recommendations exported.")
    print(f"Output file saved to: {output_path}")


    # print total units and total costs, as well as budget checking
    print(f"Total units to order: {total_order_units}")
    print(f"Total cost of order: ${total_order_costs:.2f}")

    if total_order_costs > total_budget:
        print(f"Warning: Total order cost exceeds budget! By ${total_order_costs - total_budget:.2f}")
    else:
        print(f"Total order cost is within budget. Remaining budget: ${total_budget - total_order_costs:.2f}")


if __name__ == "__main__":
    try: 
        main()
    except (ValueError, FileNotFoundError) as error:
        print(f"Inventory processing failed: {error}")
        raise SystemExit(1)

# NEXT SESSION:
# Inspect candidate products for large purchases and cancellations.
# Confirm product selection and prepare daily sales histories.