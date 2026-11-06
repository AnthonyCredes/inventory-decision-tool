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

Install the project dependencies:

```powershell
.\.venv/Scripts/python.exe -m pip install -r requirements.txt
```

Development environment: Python 3.14.4 on Windows.

## Limitations

The budget is set in main() in PythonCodingFunIG.py.
The program checks affordability but does not choose an affordable
combination of purchases when the full order exceeds the budget.
Fixed stock targets are inputs, not estimates based on demand.

## Practice analysis scripts

Run these commands from the project folder after setting up the
virtual environment and installing requirements.txt:

```powershell
.\.venv\Scripts\python.exe sales_analysis.py
.\.venv\Scripts\python.exe sales_cleaning.py
.\.venv\Scripts\python.exe numpy_practice.py
.\.venv\Scripts\python.exe sql_practice.py
```

- sales_analysis.py summarizes complete practice sales data and exports charts.
- sales_cleaning.py separates usable records from records needing review.
- numpy_practice.py demonstrates numerical demand and stock scenarios.
- sql_practice.py rebuilds a practice SQLite database and queries sales revenue.

Findings and limitations are documented in analysis_notes.md.
All current sales datasets are synthetic practice data.

## Real-data inventory baseline

From the project folder, run:

```powershell
.\.venv\Scripts\python.exe run_baseline.py
```

Requires the UCI workbook at:
data/raw/Online Retail.xlsx

The first run creates a local cache. If the workbook changes,
delete data/raw/online_retail_cache.pkl before rerunning.

The workflow:
- Prepares daily recorded positive sales for product 85099B
- Calculates stock targets using January-June 2011.
- Compares 1-, 2-, and 7-day coverage settings using July 2011.
- Exports data/working/policy_comparison.csv.

July is a development comparison period, not an untouched final test.

Simulation assumptions:
- Starting stock: 300 units.
- Daily replenishment with immediate arrival before demand.
- Unlimited purchasing capacity; no budget constraint.
- Unfulfilled demand is lost.
- Recorded positive sales are a demand proxy, not verified true demand.
- Dates without qualifying reocrds contribute zero recorded sales.

Run the simulation checks:

```powershell
.\.venv\Scripts\python.exe test_simulation.py
```

See dataset_notes.md for provenance and data limitations.
