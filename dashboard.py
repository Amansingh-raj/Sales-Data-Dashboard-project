import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv('data/sales_data.csv')

# -------------------------------
# Data Cleaning
# -------------------------------
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# -------------------------------
# Feature Engineering
# -------------------------------
df['Month'] = df['Date'].dt.month
df['Month_Name'] = df['Date'].dt.strftime('%b')
df['Year'] = df['Date'].dt.year

# -------------------------------
# KPI Metrics
# -------------------------------
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_quantity = df['Quantity'].sum()

print("\n===== KPI DASHBOARD =====")
print(f"Total Sales: ₹{total_sales}")
print(f"Total Profit: ₹{total_profit}")
print(f"Total Quantity Sold: {total_quantity}")

# -------------------------------
# Monthly Sales Trend
# -------------------------------
monthly_sales = df.groupby('Month_Name')['Sales'].sum()

plt.figure()
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()
plt.show()

# -------------------------------
# Top Selling Products
# -------------------------------
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)

plt.figure()
top_products.plot(kind='bar')
plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

# -------------------------------
# Sales by Region
# -------------------------------
region_sales = df.groupby('Region')['Sales'].sum()

plt.figure()
region_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales by Region")
plt.ylabel("")
plt.show()

# -------------------------------
# Category Analysis
# -------------------------------
category_sales = df.groupby('Category')['Sales'].sum()

plt.figure()
sns.barplot(x=category_sales.index, y=category_sales.values)
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# -------------------------------
# Profit Analysis
# -------------------------------
plt.figure()
sns.scatterplot(x=df['Sales'], y=df['Profit'])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# Insights
# -------------------------------
print("\n===== INSIGHTS =====")
print("Top Product:", top_products.idxmax())
print("Best Region:", region_sales.idxmax())
print("Best Month:", monthly_sales.idxmax())
print("Most Profitable Category:", df.groupby('Category')['Profit'].sum().idxmax())
