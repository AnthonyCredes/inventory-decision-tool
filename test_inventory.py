from pathlib import Path
from PythonCodingFunIG import calculate_order, parse_stock, parse_unit_cost, load_inventory, export_recommendations
from tempfile import TemporaryDirectory
import csv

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
    raise AssertionError("Expected ValueError for nonnumeric unit cost.")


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


with TemporaryDirectory() as temporary_folder:
    test_path = Path(temporary_folder) / "inventory.csv"
    test_path.write_text(
        "name, current_stock,target_stock\n"
        "Notebook,17,20\n",
        encoding="utf-8"
    )

    try:
        load_inventory(test_path)
    except ValueError as error:
        assert "missing required column: unit_cost" in str(error)
    else:
        raise AssertionError("Expected rejection of a missing unit_cost column.")

with TemporaryDirectory() as temporary_folder:
    test_path = Path(temporary_folder) / "inventory.csv"
    test_path.write_text(
        "name,current_stock,target_stock,unit_cost\n"
        "Notebook,17,20,-0.75\n",
        encoding="utf-8"
    )

    try:
        load_inventory(test_path)
    except ValueError as error:
        assert "unit cost cannot be negative" in str(error)
    else:
        raise AssertionError("Expected rejection of a negative unit cost.")


with TemporaryDirectory() as temporary_folder:
    test_path = Path(temporary_folder) / "inventory.csv"
    test_path.write_text(
        "name,current_stock,target_stock,unit_cost\n"
        "Notebook,17,20,2.50,unexpected\n",
        encoding="utf-8"
    )

    try:
        load_inventory(test_path)
    except ValueError as error:
        assert "extra fields" in str(error)
    else:
        raise AssertionError("Expected rejection of extra CSV fields.")

with TemporaryDirectory() as temporary_folder:
    test_path = Path(temporary_folder) / "inventory.csv"
    test_path.write_text(
        "name,current_stock,target_stock,unit_cost\n"
        "Notebook,17,20\n",
        encoding="utf-8"
    )

    try:
        load_inventory(test_path)
    except ValueError as error:
        assert "missing fields" in str(error)
    else:
        raise AssertionError("Expected rejection of missing CSV fields.")


for invalid_price in ["nan", "inf", "-inf"]:
    with TemporaryDirectory() as temporary_folder:
        test_path = Path(temporary_folder) / "inventory.csv"
        test_path.write_text(
            "name,current_stock,target_stock,unit_cost\n"
            f"Notebook,17,20,{invalid_price}\n",
            encoding="utf-8"
        )

        try:
            load_inventory(test_path)
        except ValueError as error:
            assert "unit cost must be finite" in str(error)
        else:
            raise AssertionError(
                f"Expected rejection of price {invalid_price!r}."
            )


with TemporaryDirectory() as temporary_folder:
    output_path = Path(temporary_folder) / "recommendations.csv"
    recommendations = [
        {"name": "Notebook", "suggested_order" : 3, "order_cost": 7.5}
    ]

    export_recommendations(output_path, recommendations)

    with output_path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        assert reader.fieldnames == ["name", "suggested_order", "order_cost"]
        exported_rows = list(reader)

    assert len(exported_rows) == 1
    assert exported_rows[0]["name"] == "Notebook"
    assert int(exported_rows[0]["suggested_order"]) == 3
    assert float(exported_rows[0]["order_cost"]) == 7.5


print("All inventory tests passed")
