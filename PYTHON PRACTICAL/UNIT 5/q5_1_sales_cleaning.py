# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
nan = np.nan

data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1016],
    "Date":       ["2026-01-05", "2026-01-06", "2026-01-08", "2026-01-10", "2026-01-12", "2026-01-15",
                   "2026-01-18", "2026-01-20", "2026-01-22", "2026-01-25", "2026-01-27", "2026-01-29",
                   "2026-02-01", "2026-02-03", "2026-02-05", "2026-02-07"],
    "Region":     ["North", "South", "East", nan, "North", "West", "South", "East", "North", "West",
                   "South", "East", "North", "West", "South", "East"],
    "Category":   ["Electronics", "Furniture", "Electronics", "Stationery", "Furniture", "Electronics",
                   "Stationery", "Furniture", "Electronics", "Stationery", "Electronics", "Furniture",
                   "Stationery", "Electronics", "Furniture", "Stationery"],
    "Product":    ["Laptop", "Chair", "Phone", "Pen Box", "Desk", "Tablet", "Notebook", "Sofa",
                   "Monitor", "Stapler", "Camera", "Shelf", "Marker", "Speaker", "Table", "Files"],
    "Units_Sold": [5, 12, nan, 200, 8, 15, 300, nan, 10, 150, 6, 9, 250, 20, 7, 180],
    "Unit_Price": [55000, 3500, 25000, 120, nan, 18000, 45, 22000, 12000, nan, 30000, 4200, 60, 3500, 9000, 85],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 5]]], ignore_index=True)   # 2 intentional duplicate rows

print("RAW DATA SHAPE:", df.shape)
print("Missing values:\n", df.isna().sum(), "\n")
print("Duplicates:", df.duplicated().sum())

# ---- Cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
print("After cleaning:", df.shape, "| missing =", int(df.isna().sum().sum()))

# ---- Series arithmetic with index alignment ----
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total_sales = units * price                          # aligned on Order_ID index
df = df.set_index("Order_ID")
df["Total_Sales"] = total_sales

# ---- loc / iloc filtering ----
print("\nloc  - North region, selected columns:")
print(df.loc[df["Region"] == "North", ["Product", "Total_Sales"]])
print("\niloc - first 3 rows, first 4 columns:")
print(df.iloc[:3, :4])
print("\nloc  - Total_Sales > 100000:")
print(df.loc[df["Total_Sales"] > 100000, ["Product", "Region", "Total_Sales"]])

# ---- Grouped summaries ----
print("\nGroupBy Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nGroupBy Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nGroupBy Region + Category (sum):")
print(df.groupby(["Region", "Category"])["Total_Sales"].sum())
print("\nDescribe:")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "cleaned_sales.csv"))
print("\nSaved cleaned_sales.csv")