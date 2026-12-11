
-- DAY 3: SQL AGGREGATIONS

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



-- 1. COUNT: Count total sales records
SELECT COUNT(*) AS total_sales
FROM sales;

-- 2. SUM: Calculate total revenue
SELECT SUM(sales_amount) AS total_revenue
FROM sales;

-- 3. AVG: Calculate average sales amount
SELECT AVG(sales_amount) AS average_sales
FROM sales;

-- 4. MAX: Find the highest sale
SELECT MAX(sales_amount) AS highest_sale
FROM sales;

-- 5. MIN: Find the lowest sale
SELECT MIN(sales_amount) AS lowest_sale
FROM sales;


-- 6. GROUP BY REGION
SELECT
    region,
    SUM(sales_amount) AS total_revenue
FROM sales
GROUP BY region;

-- 7. GROUP BY CATEGORY
SELECT
    category,
    SUM(sales_amount) AS total_revenue
FROM sales
GROUP BY category;

-- 8. GROUP BY MONTH
SELECT
    strftime('%Y-%m', sale_date) AS sales_month,
    SUM(sales_amount) AS monthly_revenue
FROM sales
GROUP BY strftime('%Y-%m', sale_date);


-- Filter grouped results using HAVING
SELECT
    region,
    SUM(sales_amount) AS total_revenue
FROM sales
GROUP BY region
HAVING SUM(sales_amount) > 70000;


-- Window Function: Running Total of Sales
SELECT
    sale_id,
    region,
    sales_amount,
    SUM(sales_amount) OVER (
        ORDER BY sale_id
    ) AS running_total
FROM sales;
