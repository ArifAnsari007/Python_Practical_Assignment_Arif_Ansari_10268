# Name: __________  Roll No: __________  Unit: 5  Question: 5.1
import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1, 16)),
    "Date": ["2026-12-01"] * 15,
    "Region": ["North", "South", "East", "West", "North", "South", "East",
               "West", "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Food", "Tech", "Food", "Clothing", "Tech", "Food", "Clothing",
                 "Tech", "Food", "Clothing", "Tech", "Food", "Tech", "Food", "Clothing"],
    "Product": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O"],
    "Units_Sold": [2, 3, np.nan, 4, 5, 2, 3, 1, 6, np.nan, 2, 3, 4, 5, 2],
    "Unit_Price": [100, 200, 150, np.nan, 300, 120, 250, 400, 100, 180, 220, 130, 310, 140, 260]
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # add 2 duplicate rows

print("Original rows:", len(df))
df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Series arithmetic: align values by matching index
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\nCleaned data:\n", df)
print("\nUsing loc:\n", df.loc[df["Region"] == "North", ["Order_ID", "Total_Sales"]])
print("\nUsing iloc:\n", df.iloc[:5, :])

print("\nSummary by Region:\n",
      df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Category:\n",
      df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe(include="all"))
df.to_csv("cleaned_sales.csv", index=False)
