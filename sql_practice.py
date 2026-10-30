from pathlib import Path
import sqlite3
import pandas as pd

project_folder = Path(__file__).parent
sales = pd.read_csv(project_folder / "sales_practice.csv")

with sqlite3.connect(project_folder / "sales_practice.db") as connection:
    sales.to_sql("sales", connection, if_exists="replace", index=False)
    
    query = """
        SELECT name, SUM(units_sold * unit_price) AS total_revenue
        FROM sales
        GROUP BY name
        ORDER BY total_revenue DESC
    """

    result = pd.read_sql_query(query, connection)
    print(result)

connection.close()
