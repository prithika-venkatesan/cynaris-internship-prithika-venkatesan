import sqlite3

# Connect to an in-memory database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Read and execute Day 4 SQL file
with open("queries_day4.sql", "r") as file:
    sql_script = file.read()

cursor.executescript(sql_script)

# Execute Task 1 query separately
cursor.execute("""
SELECT *
FROM sales
WHERE sales_amount > (
    SELECT AVG(sales_amount)
    FROM sales
);
""")

print("TASK 1: SALES ABOVE AVERAGE")
for row in cursor.fetchall():
    print(row)

# Task 2: Correlated subquery
cursor.execute("""
SELECT *
FROM sales s1
WHERE sales_amount = (
    SELECT MAX(s2.sales_amount)
    FROM sales s2
    WHERE s2.region = s1.region
);
""")

print("\nTASK 2: TOP-PERFORMING SALE IN EACH REGION")
for row in cursor.fetchall():
    print(row)

# Task 3: CTE using WITH clause
cursor.execute("""
WITH average_sales AS (
    SELECT AVG(sales_amount) AS avg_amount
    FROM sales
)
SELECT *
FROM sales
WHERE sales_amount > (
    SELECT avg_amount
    FROM average_sales
);
""")

print("\nTASK 3: CTE - SALES ABOVE AVERAGE")
for row in cursor.fetchall():
    print(row)

# Task 4: Chain two CTEs
cursor.execute("""
WITH regional_sales AS (
    SELECT region, SUM(sales_amount) AS total_revenue
    FROM sales
    GROUP BY region
),
high_sales AS (
    SELECT *
    FROM regional_sales
    WHERE total_revenue > 70000
)
SELECT *
FROM high_sales;
""")

print("\nTASK 4: REGIONS WITH SALES ABOVE 70000")
for row in cursor.fetchall():
    print(row)

conn.close()