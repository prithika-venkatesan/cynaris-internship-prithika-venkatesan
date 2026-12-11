-- DAY 4: SQL SUBQUERIES AND CTEs

-- Task 1: Non-correlated subquery
-- Find sales transactions above average sales
-- Create sales table
CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    sale_date TEXT,
    region TEXT,
    category TEXT,
    product TEXT,
    quantity INTEGER,
    unit_price REAL,
    sales_amount REAL
);

-- Insert sample sales data
INSERT INTO sales VALUES
(1, '2026-01-05', 'North', 'Electronics', 'Laptop', 2, 50000, 100000),
(2, '2026-01-10', 'South', 'Furniture', 'Chair', 5, 2000, 10000),
(3, '2026-01-15', 'East', 'Electronics', 'Phone', 3, 15000, 45000),
(4, '2026-02-02', 'North', 'Furniture', 'Table', 2, 8000, 16000),
(5, '2026-02-12', 'South', 'Electronics', 'Laptop', 1, 50000, 50000),
(6, '2026-02-20', 'West', 'Furniture', 'Chair', 4, 2000, 8000),
(7, '2026-03-05', 'East', 'Electronics', 'Phone', 2, 15000, 30000),
(8, '2026-03-10', 'North', 'Furniture', 'Table', 3, 8000, 24000),
(9, '2026-03-15', 'West', 'Electronics', 'Laptop', 1, 50000, 50000),
(10, '2026-03-20', 'South', 'Furniture', 'Chair', 6, 2000, 12000);

SELECT *
FROM sales
WHERE sales_amount > (
    SELECT AVG(sales_amount)
    FROM sales
);

-- Task 2: Correlated subquery
-- Find top-performing sale in each region

SELECT *
FROM sales s1
WHERE sales_amount = (
    SELECT MAX(s2.sales_amount)
    FROM sales s2
    WHERE s2.region = s1.region
);

-- Task 3: Rewrite nested subquery using CTE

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

-- Task 4: Chain two CTEs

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