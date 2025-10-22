
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Connect to the database
db_path = "../db/lesson.db"  # relative path from assignment12 folder
conn = sqlite3.connect(db_path)

# SQL query to calculate revenue per employee
query = """
SELECT e.last_name, SUM(p.price * l.quantity) AS revenue
FROM employees e
JOIN orders o ON e.employee_id = o.employee_id
JOIN line_items l ON o.order_id = l.order_id
JOIN products p ON l.product_id = p.product_id
GROUP BY e.employee_id;
"""

# Load query results into a Pandas DataFrame
employee_results = pd.read_sql_query(query, conn)

# Close the database connection
conn.close()

# Plotting the results
plt.figure(figsize=(10, 6))
plt.bar(employee_results['last_name'], employee_results['revenue'], color='skyblue')
plt.title('Revenue by Employee')
plt.xlabel('Employee Last Name')
plt.ylabel('Revenue')
plt.xticks(rotation=45)
plt.tight_layout()  # Adjust layout so labels aren't cut off
plt.show()
