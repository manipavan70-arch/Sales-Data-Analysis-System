import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("sales_data.csv")

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

print("\nSales Data")
print(df)

# Total Revenue
total_revenue = df["Revenue"].sum()

print("\nTotal Revenue:")
print(total_revenue)

# Product Wise Revenue
product_sales = df.groupby("Product")["Revenue"].sum()

print("\nRevenue By Product:")
print(product_sales)

# Top Product
top_product = product_sales.idxmax()

print("\nTop Selling Product:")
print(top_product)

# Monthly Revenue
df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month

monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Chart 1
product_sales.plot(kind="bar")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.show()

# Chart 2
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.show()