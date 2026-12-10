-- CYNARIS SOLUTIONS
-- DAY 2: SQL JOINS

-- 1. CREATE TABLES

CREATE TABLE employees (
    emp_id INTEGER,
    name TEXT,
    dept_id INTEGER,
    manager_id INTEGER
);

CREATE TABLE departments (
    dept_id INTEGER,
    department TEXT
);

-- 2. INSERT DATA

INSERT INTO employees VALUES
(1, 'Arun', 10, NULL),
(2, 'Priya', 20, 1),
(3, 'Kavin', 30, 1),
(4, 'Divya', 10, 2),
(5, 'Ravi', NULL, 2);

INSERT INTO departments VALUES
(10, 'HR'),
(20, 'IT'),
(40, 'Sales');


-- TASK 1: INNER JOIN

SELECT e.name, d.department
FROM employees AS e
INNER JOIN departments AS d
ON e.dept_id = d.dept_id;


-- TASK 1: LEFT JOIN

SELECT e.name, d.department
FROM employees AS e
LEFT JOIN departments AS d
ON e.dept_id = d.dept_id;


-- TASK 1: RIGHT JOIN

SELECT e.name, d.department
FROM employees AS e
RIGHT JOIN departments AS d
ON e.dept_id = d.dept_id;


-- TASK 1: FULL OUTER JOIN

SELECT e.name, d.department
FROM employees AS e
FULL OUTER JOIN departments AS d
ON e.dept_id = d.dept_id;


-- TASK 2: DUPLICATE ROWS

-- Insert an accidental duplicate
INSERT INTO departments VALUES (10, 'HR');

-- Display JOIN results with duplicates
SELECT e.name, d.department
FROM employees AS e
INNER JOIN departments AS d
ON e.dept_id = d.dept_id;

-- Remove accidental duplicate
DELETE FROM departments
WHERE rowid = (
    SELECT MAX(rowid)
    FROM departments
    WHERE dept_id = 10
);

-- Display corrected results
SELECT e.name, d.department
FROM employees AS e
INNER JOIN departments AS d
ON e.dept_id = d.dept_id;


-- TASK 3: SELF JOIN

SELECT
    e.name AS employee,
    m.name AS manager
FROM employees AS e
LEFT JOIN employees AS m
ON e.manager_id = m.emp_id;


-- TASK 4: TABLE ALIASES

SELECT
    e.name,
    d.department
FROM employees AS e
INNER JOIN departments AS d
ON e.dept_id = d.dept_id;