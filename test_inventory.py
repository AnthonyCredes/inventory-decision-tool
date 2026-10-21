from PythonCodingFunIG import calculate_order, parse_stock

assert calculate_order(7, 20) == 13
assert calculate_order(15, 10) == 0
assert calculate_order(10, 10) == 0
print("Inventory tests have been passed.")

invalid_row = {"name": "Notebook", "current_stock": "five"}
valid_row = {"name": "Notebook", "current_stock": "0"}
assert parse_stock(valid_row, "current_stock") == 0


try:
    parse_stock(invalid_row, "current_stock")
except ValueError:
    pass
else:
    raise AssertionError("Expected ValueError for nonnumeric stock.")

