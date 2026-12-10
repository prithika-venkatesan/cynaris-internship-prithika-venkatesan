import sqlite3

# Create database connection
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create employees table
cursor.execute("""
CREATE TABLE employees (
    emp_id INTEGER,
    name TEXT,
    dept_id INTEGER,
    manager_id INTEGER
)
""")

# Create departments table
cursor.execute("""
CREATE TABLE departments (
    dept_id INTEGER,
    department TEXT
)
""")

# Insert employee records
cursor.executemany("""
INSERT INTO employees VALUES (?, ?, ?, ?)
""", [
    (1, "Arun", 10, None),
    (2, "Priya", 20, 1),
    (3, "Kavin", 30, 1),
    (4, "Divya", 10, 2),
    (5, "Ravi", None, 2)
])

# Insert department records
cursor.executemany("""
INSERT INTO departments VALUES (?, ?)
""", [
    (10, "HR"),
    (20, "IT"),
    (40, "Sales")
])

conn.commit()

print("Employees and Departments tables created successfully!")

# TASK 1: INNER JOIN

print("\n--- INNER JOIN ---")

cursor.execute("""
SELECT employees.name, departments.department
FROM employees
INNER JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# TASK 2: LEFT JOIN

print("\n--- LEFT JOIN ---")

cursor.execute("""
SELECT employees.name, departments.department
FROM employees
LEFT JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# TASK 3: RIGHT JOIN

print("\n--- RIGHT JOIN ---")

cursor.execute("""
SELECT employees.name, departments.department
FROM employees
RIGHT JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# TASK 4: FULL OUTER JOIN

print("\n--- FULL OUTER JOIN ---")

cursor.execute("""
SELECT employees.name, departments.department
FROM employees
FULL OUTER JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# TASK 2: UNDERSTANDING DUPLICATES

# Insert an accidental duplicate department
cursor.execute("""
INSERT INTO departments VALUES (10, 'HR')
""")

print("\n--- JOIN WITH DUPLICATES ---")

cursor.execute("""
SELECT employees.name, departments.department
FROM employees
INNER JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# FIX: Remove the accidental duplicate
cursor.execute("""
DELETE FROM departments
WHERE rowid = (
    SELECT MAX(rowid)
    FROM departments
    WHERE dept_id = 10
)
""")

print("\n--- AFTER FIXING DUPLICATES ---")

cursor.execute("""
SELECT employees.name, departments.department
FROM employees
INNER JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# TASK 3: SELF JOIN

print("\n--- SELF JOIN: EMPLOYEE AND MANAGER ---")

cursor.execute("""
SELECT 
    e.name AS employee,
    m.name AS manager
FROM employees e
LEFT JOIN employees m
ON e.manager_id = m.emp_id
""")

for row in cursor.fetchall():
    print(row)

# TASK 4: TABLE ALIASES

print("\n--- JOIN USING TABLE ALIASES ---")

cursor.execute("""
SELECT 
    e.name,
    d.department
FROM employees AS e
INNER JOIN departments AS d
ON e.dept_id = d.dept_id
""")

for row in cursor.fetchall():
    print(row)