"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation
"""

import pandas as pd
import numpy as np


def main():
    data = {
        "Order_ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 2, 5],
        "Date": pd.date_range("2026-01-01", periods=15).tolist() + [pd.Timestamp("2026-01-02"), pd.Timestamp("2026-01-05")],
        "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North", "South", None, "West", "North", "South", "East", "South", "North"],
        "Category": ["Electronics", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Home", "Clothing", "Electronics", "Clothing", "Clothing"],
        "Product": ["Laptop", "Shirt", "Phone", "Lamp", "Jacket", "Tablet", "Chair", "Jeans", "Headphones", "Table", "Shoes", "Monitor", "Sofa", "Cap", "Mouse", "Shirt", "Jacket"],
        "Units_Sold": [2, 5, np.nan, 4, 3, 2, 1, 6, np.nan, 2, 3, 1, 2, 8, 10, 5, 3],
        "Unit_Price": [50000, 1200, 20000, 1500, 3000, 25000, 4000, np.nan, 2500, 8000, 2000, 12000, 15000, 500, 600, 1200, 3000],
    }

    df = pd.DataFrame(data)
    print("Initial shape (with duplicates & NaNs):", df.shape)

    # Remove duplicate rows
    df = df.drop_duplicates().copy()
    print("After removing duplicates:", df.shape)

    # Impute missing values
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

    # Compute Total_Sales using Series arithmetic
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    # Filtering with loc and iloc
    print("\nTop 3 rows using iloc:")
    print(df.iloc[:3])

    print("\nElectronics orders using loc:")
    print(df.loc[df["Category"] == "Electronics", ["Order_ID", "Region", "Product", "Total_Sales"]])

    # Grouped summaries
    print("\nSummary by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

    print("\nSummary by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

    print("\nStatistical Description:")
    print(df.describe())


if __name__ == "__main__":
    main()
