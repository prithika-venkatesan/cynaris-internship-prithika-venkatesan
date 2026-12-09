
import sqlite3
import pandas as pd

# Step 1: Create database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Step 2: Create sales table
cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
""")

# Step 3: Insert sales records
cursor.executemany("""
INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?)
""", [
    (1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
    (2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
    (3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
    (4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
    (5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
    (6, 'Headphones', 'South', 8000, '2026-03-15', 10, 0.00),
    (7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
    (8, 'Laptop', 'East', 85000, '2026-04-20', 3, 0.10),
    (9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
    (10, 'Headphones', 'North', 8000, '2026-02-28', 8, 0.05),
    (11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
    (12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
])

conn.commit()

print("Sales database created successfully!")

print("\nQUERY 1: All Sales Records")
result = pd.read_sql(
    "SELECT * FROM sales",
    conn
)
print(result)

print("\nQUERY 2: Product and Amount of Sales Records")
result = pd.read_sql(
    "SELECT product, amount FROM sales",
    conn
)
print(result)

print("\nQUERY 3: North Region sales records")
result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'",
    conn
)
print(result)

print("\nQUERY 4: Sales Records with Amount > 50000")
result = pd.read_sql(
    "SELECT * FROM sales WHERE amount > 50000",
    conn
)
print(result)

print("\nQUERY 5: Sales Records with Amount > 30000 in North Region")
result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North' AND amount > 30000",
    conn
)
print(result)

print("\nQUERY 6: Sales Records in North or South Region")
result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North' OR region = 'South'",
    conn
)
print(result)

print("\nQUERY 7: Sales records NOT in North Region")
result = pd.read_sql(
    "SELECT * FROM sales WHERE NOT region = 'North'",
    conn
)
print(result)

print("\nQUERY 8: Sales Records with Product starting with 'L'")
result = pd.read_sql(
    "SELECT * FROM sales WHERE product LIKE 'L%'",
    conn
)
print(result)


print("\nQUERY 9: Sales Records with Amount between 30000 and 50000")
result = pd.read_sql(
    "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000",
    conn
)
print(result)

print("\nQUERY 10: Sales Records with NULL Discount")
result = pd.read_sql(
    "SELECT * FROM sales WHERE discount IS NULL",
    conn
)
print(result)

result.to_csv('north_sales.csv', index=False)

print("CSV exported successfully!")


# Export North region sales to CSV

north_result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'",
    conn
)

north_result.to_csv('north_sales.csv', index=False)

print("Exported to north_sales.csv")
