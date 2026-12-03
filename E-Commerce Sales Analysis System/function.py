import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

def product_revenue_analysis(df):
    best_10_products = df.nlargest(10, "Total")

    product = best_10_products["Description"]
    revenue = best_10_products["Total"]

    plt.figure(figsize=(12, 6))
    plt.bar(product, revenue, color="skyblue")

    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Products")
    plt.ylabel("Revenue")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("graphs/product_revenue.png", dpi=300, bbox_inches="tight")

    
def monthly_revenue_analysis(df):
    os.makedirs("graphs", exist_ok=True)

    
    monthly_revenue = df.groupby(df["InvoiceDate"].dt.month)["Total"].sum()

    months = monthly_revenue.index
    revenue = monthly_revenue.values

    plt.figure(figsize=(12, 6))

    plt.bar(months, revenue, color="steelblue", width=0.6)

    plt.title("Monthly Revenue Analysis")
    plt.xlabel("Months")
    plt.ylabel("Total Revenue")

    plt.xticks(range(1, 13), [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ])

    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("graphs/monthly_revenue.png", dpi=300, bbox_inches="tight")

def clean_data(df):

    df = df.copy()

    # Find the most common description for each StockCode
    product_descriptions = (
        df.dropna(subset=["Description"])
          .groupby("StockCode")["Description"]
          .agg(lambda x: x.mode().iloc[0] if not x.mode().empty else None)
    )

    # Fill missing descriptions
    df["Description"] = df["Description"].fillna(
        df["StockCode"].map(product_descriptions)
    )

    # Remove rows with missing descriptions
    df = df.dropna(subset=["Description"])

    # Save cleaned dataset
    df.to_csv("clean.csv", index=False)

    return df
