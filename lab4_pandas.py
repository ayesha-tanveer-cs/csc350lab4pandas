"""CSC350 Lab 4: Pandas hands-on
Name:
Roll number:

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# Task 1: Load and explore
print("\n=== Task 1 ===")

# 1a. Read sales.csv
df = pd.read_csv("sales.csv")

# Print first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# 1b. Print shape and column names
print("\nShape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 1c. Print describe rounded to 1 decimal
print("\nDescriptive Statistics:")
print(df.describe().round(1))

# 1d. Count different products
print("\nDifferent Products:")
print(df["product"].nunique())




# =====================================================================


# Task 2: Select, filter, sort
print("\n=== Task 2 ===")

# 2a. Print product and qty columns, first 3 rows
print("\nProduct and Qty:")
print(df[["product", "qty"]].head(3))

# 2b. Print city of row with label 3
print("\nCity of row 3:")
print(df.loc[3, "city"])

# 2c. Print all orders from Lahore
print("\nOrders from Lahore:")
print(df[df["city"] == "Lahore"])

# 2d. Electronics orders with price above 1000
print("\nElectronics orders with price above 1000:")
print(df[(df["product"] == "Electronics") & (df["price"] > 1000)]
      [["product", "city", "price"]])

# 2e. Print 3 orders with largest qty
print("\nTop 3 Orders by Quantity:")
print(df.nlargest(3, "qty")[["product", "qty"]])
# =====================================================================



# Task 3: Analyse
print("\n=== Task 3 ===")

# 3a. Add revenue column and print total revenue
df["revenue"] = df["qty"] * df["price"]

print("\nTotal Revenue:")
print(df["revenue"].sum())

# 3b. Total revenue for each category
print("\nRevenue by Category:")
print(df.groupby("category")["revenue"].sum())

# 3c. Total revenue for each city, largest first
print("\nRevenue by City:")
print(df.groupby("city")["revenue"].sum().sort_values(ascending=False))

# 3d. Top 3 products by total qty sold
print("\nTop 3 Products:")
print(df.groupby("product")["qty"].sum().nlargest(3))

# 3e. Biggest order
print("\nBiggest Order:")
index = df["revenue"].idxmax()

print(df.loc[index, ["order_id", "product", "revenue"]])

# 3f. Add size column
df["size"] = np.where(df["revenue"] >= 3000, "Big", "Small")

print("\nBig and Small Orders:")
print(df["size"].value_counts())
# =====================================================================

# Task 4: Data Cleaning
print("\n=== Task 4 ===")

# 4a. Read sales_messy.csv
m = pd.read_csv("sales_messy.csv")

print("\nMissing Values:")
print(m.isnull().sum())

# 4b. Remove duplicate rows
m = m.drop_duplicates()

# 4c. Fix city names
m["city"] = m["city"].str.strip().str.title()

# 4d. Convert qty to numbers
m["qty"] = pd.to_numeric(m["qty"], errors="coerce")

# 4e. Fill missing prices with median
m["price"] = m["price"].fillna(m["price"].median())

# 4f. Drop rows with remaining missing values
m = m.dropna()

print("\nCleaned Data:")
print(m)

print("\nShape:")
print(m.shape)

# 4g. Save cleaned data
m.to_csv("sales_clean.csv", index=False)

print("\nFile saved successfully!")

