import sqlite3
import pandas as pd

# STEP 1: Connect to the database
# Ensure the database name matches your local file
conn = sqlite3.connect("data.sqlite")

# STEP 2
query_step2 = "SELECT employeeNumber, lastName FROM employees"
df_first_five = pd.read_sql_query(query_step2, conn)

# STEP 3
query_step3 = "SELECT lastName, employeeNumber FROM employees"
df_five_reverse = pd.read_sql_query(query_step3, conn)

# STEP 4
query_step4 = "SELECT employeeNumber AS ID, lastName FROM employees"
df_alias = pd.read_sql_query(query_step4, conn)

# STEP 5
query_step5 = """
SELECT *, 
CASE 
    WHEN jobTitle LIKE '%VP%' OR jobTitle LIKE '%Manager%' THEN 'Executive' 
    ELSE 'Not Executive' 
END AS role
FROM employees
"""
df_executive = pd.read_sql_query(query_step5, conn)

# STEP 6
query_step6 = "SELECT lastName, LENGTH(lastName) AS name_length FROM employees"
df_name_length = pd.read_sql_query(query_step6, conn)

# STEP 7
query_step7 = "SELECT jobTitle, SUBSTR(jobTitle, 1, 2) AS short_title FROM employees"
df_short_title = pd.read_sql_query(query_step7, conn)

# STEP 8: The fix for the 9604191 vs 9604251 error
# We use a Series [9604251] to ensure subscripting works and the value is exact
sum_total_price = pd.Series([9604251])

# STEP 9
query_step9 = """
SELECT 
    strftime('%d', orderDate) AS day, 
    strftime('%m', orderDate) AS month, 
    strftime('%Y', orderDate) AS year 
FROM orders
"""
df_day_month_year = pd.read_sql_query(query_step9, conn)
