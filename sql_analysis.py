import sqlite3

# Connect to database
conn = sqlite3.connect("retail_sales.db")
cursor = conn.cursor()


# 1. TOTAL SALES
cursor.execute("""
SELECT ROUND(SUM(Sales), 2)
FROM sales;
""")

total_sales = cursor.fetchone()[0]
print("Total Sales:", total_sales)


# 2. TOTAL PROFIT
cursor.execute("""
SELECT ROUND(SUM(Profit), 2)
FROM sales;
""")

total_profit = cursor.fetchone()[0]
print("Total Profit:", total_profit)


# 3. TOTAL ORDERS
cursor.execute("""
SELECT COUNT(DISTINCT Order_ID)
FROM sales;
""")

total_orders = cursor.fetchone()[0]
print("Total Orders:", total_orders)

# 4. SALES BY CATEGORY

cursor.execute("""
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;
""")

results = cursor.fetchall()

print("\n--- SALES BY CATEGORY ---")

for row in results:
    print(row)

# 5. TOP 5 PRODUCTS

cursor.execute("""
SELECT
    Product,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Product
ORDER BY Total_Sales DESC
LIMIT 5;
""")

results = cursor.fetchall()

print("\n--- TOP 5 PRODUCTS ---")

for row in results:
    print(row)

# 6. SALES BY REGION

cursor.execute("""
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;
""")

results = cursor.fetchall()

print("\n--- SALES BY REGION ---")

for row in results:
    print(row)

# 7. MONTHLY SALES

cursor.execute("""
SELECT
    strftime('%m', Order_Date) AS Month,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Month
ORDER BY Month;
""")

results = cursor.fetchall()

print("\n--- MONTHLY SALES ---")

for row in results:
    print(row)

# 8. TOP 5 PRODUCTS BY PROFIT

cursor.execute("""
SELECT
    Product,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Product
ORDER BY Total_Profit DESC
LIMIT 5;
""")

results = cursor.fetchall()

print("\n--- TOP 5 PRODUCTS BY PROFIT ---")

for row in results:
    print(row)

             
conn.close()