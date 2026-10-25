# Inventory Decision Tool

Calculates replenishment quantities needed to reach fixed stock targets,
estimates purchase costs, and compares the total with a budget.

## Input

Reads inventory.csv from the same folder as PythonCodingFunIG.py.

Required columns:
name, current_stock, target_stock, unit_cost

Stock counts must be nonnegative whole numbers. Unit costs must be
nonnegative numbers. The loader checks required columns, numeric conversion,
and negative values. Additional malformed-data checks are still being developed.

## Output

Writes order_recommendations.csv with name, suggested_order, and order_cost.
Only products needing an order are included. A successful run replaces
the previous report; a loading failure leaves any previous report unchanged.

## Setup and running

Requires Python. No external packages are currently needed.

Open PowerShell in the project folder. Create the virtual environment once:

```powershell
python -m venv .venv
```

Run the program:

```powershell
.\.venv\Scripts\python.exe PythonCodingFunIG.py
```

Run the tests:

```powershell
.\.venv\Scripts\python.exe test_inventory.py
```

Alternatively, open the project in Visual Studio, select the desired
startup file, and choose Debug → Start Without Debugging.

## Limitations

The budget is set in main() in PythonCodingFunIG.py.
The program checks affordability but does not choose an affordable
combination of purchases when the full order exceeds the budget.
Fixed stock targets are inputs, not estimates based on demand.