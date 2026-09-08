import pandas as pd
import sqlite3

# Read CSV
df = pd.read_csv("retail_sales.csv")

# Connect to SQLite database
connection = sqlite3.connect("retail_sales.db")

# Create a table called sales
df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

print("Database created successfully!")