
import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Execute SQL file
with open("queries_day3.sql", "r") as file:
    sql_script = file.read()

cursor.executescript(sql_script)

# Aggregate and GROUP BY queries
    
queries = {
    "Total Sales": "SELECT COUNT(*) FROM sales",
    "Total Revenue": "SELECT SUM(sales_amount) FROM sales",
    "Average Sales": "SELECT AVG(sales_amount) FROM sales",
    "Highest Sale": "SELECT MAX(sales_amount) FROM sales",
    "Lowest Sale": "SELECT MIN(sales_amount) FROM sales",

    "Sales by Region": """
        SELECT region, SUM(sales_amount)
        FROM sales GROUP BY region
    """,

    "Sales by Category": """
        SELECT category, SUM(sales_amount)
        FROM sales GROUP BY category
    """,

    "Sales by Month": """
        SELECT strftime('%Y-%m', sale_date),
               SUM(sales_amount)
        FROM sales
        GROUP BY strftime('%Y-%m', sale_date)
    """,

    "Regions with revenue above 70000": """
        SELECT region, SUM(sales_amount)
        FROM sales
        GROUP BY region
        HAVING SUM(sales_amount) > 70000
    """,

    "Running Total using Window Function":"""
        SELECT
            sale_id,
            region,
            sales_amount,
            SUM(sales_amount) OVER (
                ORDER BY sale_id
            ) AS running_total
        FROM sales
    """

}


for title, query in queries.items():
    cursor.execute(query)
    print(f"\n{title}:")
    for row in cursor.fetchall():
        print(row)

conn.close()
