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
        "Notebook,17,20,2.5\n"
        "Pencil,4,15,0.75\n",
        encoding="utf-8"
    )

    test_products = load_inventory(test_path)

    assert len(test_products) == 2
    assert test_products[0]["name"] == "Notebook"
    assert test_products[0]["current_stock"] == 17
    assert test_products[0]["unit_cost"] == 2.5
    assert test_products[1]["current_stock"] == 4
    assert test_products[1]["unit_cost"] == .75


with TemporaryDirectory() as temporary_folder:
    missing_path = Path(temporary_folder) / "does_not_exist.csv"

    try:
        load_inventory(missing_path)
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Expected FileNotFoundError for a missing CSV")

