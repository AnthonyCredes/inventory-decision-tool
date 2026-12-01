# Inventory Constraint Projection Tool

When two products compete for the same purchasing budget, should a buyer prioritize one product or buy the cheapest units first? This project compares both policies using historical retail sales and a simulation of daily ordering, deliveries, and shortages.

In the August evaluation, prioritizing product A left **496 fewer units of A short**, but **719 more units of B short**, than buying cheaper units first. Which policy performed better depends on how costly it is to run short of each product.

## Setup

Developed with Python 3.14.4 on Windows. From the project folder in PowerShell, create a virtual environment and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Download the [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail), extract the workbook, and place it at `data/raw/Online Retail.xlsx`. Create the `data/raw` folder if needed. The first run reads the workbook and creates a local cache. If you replace the workbook, delete `data/raw/online_retail_cache.pkl` before rerunning.

## Run the budget simulation

Choose either analysis from PowerShell:

```powershell
.\.venv\Scripts\python.exe run_budget_baseline.py --scenario july
.\.venv\Scripts\python.exe run_budget_baseline.py --scenario august
```

| Scenario | Question | Output in `data/working/` |
|---|---|---|
| July development comparison | How do the two policies respond to daily budgets of 200, 300, and 400 and delivery delays of 0, 1, and 2 days? | `july_budget_scenarios.csv` (18 rows) |
| August evaluation | Does July’s policy tradeoff hold in a fresh month at a daily budget of 300 and a one-day delivery delay? | `august_budget_evaluation.csv` (2 rows) |

After running **July**, generate its comparison chart:

```powershell
.\.venv\Scripts\python.exe plot_budget_scenarios.py
```

The chart reads the July CSV without rerunning the simulation. It compares weighted shortage across budgets with the delivery delay fixed at one day and saves to `data/working/july_weighted_shortage.png`.

## How to read the results

Product A is the Jumbo Bag Red Retrospot (`85099B`); product B is the Pack of 72 Retrospot Cake Cases (`21212`). **Total shortage** counts every unfulfilled unit equally. **Weighted shortage** counts each missing A as five points and each missing B as one. Lower is better for both measures.

In July, with a one-day delivery delay, optimized purchasing reduced weighted shortage relative to cheaper-first by **2,126 points** at a daily budget of 200. At a budget of 400, the gap narrowed to **318 points**.

![July weighted shortage by daily budget for both purchasing policies](docs/july_weighted_shortage.png)

In August, with the budget and delay fixed before evaluation:

| Policy | Total spend | Total units short | Weighted shortage points |
|---|---:|---:|---:|
| Optimized purchasing | 8,274 | 5,466 | 18,834 |
| Cheaper-first | 8,224 | 5,243 | 20,595 |

July’s tradeoff repeated: optimized purchasing had **1,761 fewer weighted shortage points**, while cheaper-first had **223 fewer units short overall**. “Optimized” describes the daily purchasing decision: the solver maximizes purchase priority within that day’s budget and stock gaps. It does not guarantee the lowest shortage over the whole month.

## Data and assumptions

- Both scenarios use stock targets estimated from January–June 2011: two days of average recorded positive sales, rounded up per product. August data does not enter that calculation.
- Recorded positive sales are a proxy for demand. The data cannot show purchases customers wanted to make when an item was unavailable. A calendar day with no qualifying sales contributes zero recorded units.
- Each scenario starts with 100 units of each product and no deliveries outstanding. Unfulfilled demand is lost. Buyers account for units already on order when deciding what to purchase.
- Unit purchase costs (A: 3, B: 2), priority weights (A: 5, B: 1), starting inventory, budgets, and delivery delays are simulation assumptions. They are not verified retailer operating conditions.

See [dataset notes](dataset_notes.md) for provenance and [analysis notes](analysis_notes.md) for findings and limitations.

## Earlier tools and exercises

### Original CSV inventory tool

```powershell
.\.venv\Scripts\python.exe PythonCodingFunIG.py
.\.venv\Scripts\python.exe test_inventory.py
```

Place `inventory.csv` beside `PythonCodingFunIG.py`, with columns `name`, `current_stock`, `target_stock`, and `unit_cost`. Stock counts must be nonnegative whole numbers; unit costs must be nonnegative numbers.

This tool calculates how much to order to reach each fixed target and checks the total against the budget set in `main()`. It reports when the full order is unaffordable; the separate budget simulation above chooses purchases under a spending limit. A successful run writes `order_recommendations.csv` with `name`, `suggested_order`, and `order_cost` for products needing replenishment.

### Single-product inventory baseline

```powershell
.\.venv\Scripts\python.exe run_baseline.py
.\.venv\Scripts\python.exe test_simulation.py
```

Uses the same UCI workbook to compare 1-, 2-, and 7-day stock targets for product `85099B` in July. This simpler model starts with 300 units, assumes immediate replenishment, and has no purchasing budget limit. Results are saved to `data/working/policy_comparison.csv`.

To run the delivery-timing checks for the budget simulation:

```powershell
.\.venv\Scripts\python.exe test_delivery.py
```

### Practice scripts

| Script | Purpose |
|---|---|
| `sales_analysis.py` | Summarize synthetic sales data and export charts. |
| `sales_cleaning.py` | Separate usable sales records from records needing review. |
| `numpy_practice.py` | Explore numerical demand and stock scenarios. |
| `sql_practice.py` | Rebuild a practice SQLite database and query sales revenue. |