\#Purpose - This inventory tool takes input from a CSV with parameters such as current stock, target stock, and unit cost to calculate the necessary orders to achieve the target stock, as well as seeing whether it fits the budget. You edit the budget in the code.

\#Input - It reads the inventory.csv for input. It requires current stock, target stock, and unit cost.

\#Output - It generates order\_recommendations.csv and blocks any invalid inputs for the calculation.

\#Running it - I run it on Visual Studio

\#Limitations - It orders towards fixed targets and fixed budget, doesn't choose an affordable combination when the full order exceeds the budget.

\#venv - .\.venv\Scripts\python.exe PythonCodingFunIG.py
\#venv2 - .\.venv\Scripts\python.exe test_inventory.py