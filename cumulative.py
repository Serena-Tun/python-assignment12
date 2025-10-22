
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Connect to the database
db_path = "../db/lesson.db"  # relative path from assignment12 folder
conn = sqlite3.connect(db_path)

# SQL query to calculate total price per order
query = """
SELECT o.order_id, SUM(p.price * l.quantity) AS total_price
FROM orders o
JOIN line_items l ON o.order_id = l.order_id
JOIN products p ON l.product_id = p.product_id
GROUP BY o.order_id
ORDER BY o.order_id;
"""

# Load query results into a Pandas DataFrame
df = pd.read_sql_query(query, conn)

# Close the database connection
conn.close()

# Add cumulative revenue column
# Using cumsum() 
df['cumulative'] = df['total_price'].cumsum()

# Plotting cumulative revenue
plt.figure(figsize=(10, 6))
plt.plot(df['order_id'], df['cumulative'], marker='o', linestyle='-', color='green')
plt.title('Cumulative Revenue by Order')
plt.xlabel('Order ID')
plt.ylabel('Cumulative Revenue')
plt.grid(True)
plt.tight_layout()
plt.show()
