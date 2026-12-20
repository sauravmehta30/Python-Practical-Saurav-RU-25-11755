
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Create sales dataset
data = {
    "Order_ID": list(range(101, 116)) + [101, 105],
    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-01", "2026-12-05"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "North", "North"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food",
        "Electronics", "Clothing"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Jeans",
        "Wheat", "Tablet", "Shoes", "Sugar", "Phone",
        "Jacket", "Oil", "Mouse", "T-Shirt", "Tea",
        "Laptop", "Jeans"
    ],
    "Units_Sold": [
        2, 5, 10, np.nan, 4, 8, 3, 6, 12,
        2, 5, np.nan, 10, 7, 9, 2, 4
    ],
    "Unit_Price": [
        50000, 800, 50, 20000, np.nan, 60,
        15000, 1200, 100, 25000, 3000, 150,
        500, 700, 200, 50000, np.nan
    ]
}

df = pd.DataFrame(data)

print("--- ORIGINAL DATA ---")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing numerical values using median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill missing categorical values using mode
for col in ["Region", "Category", "Product"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Calculate total sales using Series arithmetic
df["Total_Sales"] = (
    df["Units_Sold"] * df["Unit_Price"]
)

print("\n--- CLEANED DATA ---")
print(df)

# Filtering using loc
print("\n--- SALES ABOVE 10000 ---")
print(df.loc[df["Total_Sales"] > 10000])

# Filtering using iloc
print("\n--- FIRST FIVE RECORDS ---")
print(df.iloc[:5])

# Region-wise summary
print("\n--- REGION WISE SUMMARY ---")
print(df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# Category-wise summary
print("\n--- CATEGORY WISE SUMMARY ---")
print(df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# Statistical description
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())

print("\nSales data cleaning completed successfully!")
