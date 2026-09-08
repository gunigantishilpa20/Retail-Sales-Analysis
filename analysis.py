import pandas as pd

# Load dataset
df = pd.read_csv("retail_sales.csv")

# 1. Total Sales
total_sales = df["Sales"].sum()

# 2. Total Profit
total_profit = df["Profit"].sum()

# 3. Total Orders
total_orders = df["Order_ID"].nunique()

print("----- RETAIL SALES ANALYSIS -----")

print("\nTotal Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
# 5. Sales by Product
product_sales = df.groupby("Product")["Sales"].sum()

print("\n----- SALES BY PRODUCT -----")
print(product_sales.sort_values(ascending=False))


# 6. Top 5 Products
top_products = product_sales.sort_values(ascending=False).head(5)

print("\n----- TOP 5 PRODUCTS -----")
print(top_products)


# 7. Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()

print("\n----- SALES BY REGION -----")
print(region_sales.sort_values(ascending=False))


# 8. Best Selling Product
best_product = product_sales.idxmax()

print("\nBest Selling Product:", best_product)


# 9. Best Performing Region
best_region = region_sales.idxmax()

print("Best Performing Region:", best_region)

import matplotlib.pyplot as plt

# Sales by Category Chart
category_sales = df.groupby("Category")["Sales"].sum()

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.show()


# Convert Order_Date to date format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Create Month Number
df["Month_Number"] = df["Order_Date"].dt.month

# Calculate monthly sales
monthly_sales = df.groupby("Month_Number")["Sales"].sum().sort_index()

print("\n----- MONTHLY SALES -----")
print(monthly_sales)

# Monthly Sales Chart
monthly_sales.plot(
    kind="line",
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(
    range(1, 13),
    [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]
)

plt.grid(True)
plt.tight_layout()
plt.show()