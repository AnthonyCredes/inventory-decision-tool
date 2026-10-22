from pathlib import Path
from PythonCodingFunIG import calculate_order, parse_stock, parse_unit_cost, load_inventory
from tempfile import TemporaryDirectory

assert calculate_order(7, 20) == 13
assert calculate_order(15, 10) == 0
assert calculate_order(10, 10) == 0

invalid_row = {"name": "Notebook", "current_stock": "five"}
invalid_unit_cost_row = {"name" : "Pencil", "unit_cost": "fivw"}
valid_row = {"name": "Notebook", "current_stock": "0"}
assert parse_stock(valid_row, "current_stock") == 0


try:
    parse_stock(invalid_row, "current_stock")
except ValueError:
    pass
else:
    raise AssertionError("Expected ValueError for nonnumeric stock.")

try:
    parse_unit_cost(invalid_unit_cost_row)
except ValueError:
    pass
else:
    raise AssertionError("Expected ValueError for nonnumeric stock.")


with TemporaryDirectory() as temporary_folder:
    test_path = Path(temporary_folder) / "inventory.csv"
    test_path.write_text(
        "name,current_stock,target_stock,unit_cost\n"
        "Notebook,17,20,-.75\n",
        encoding="utf-8"
    )

    try:
        load_inventory(test_path)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for a negative unit cost.")



