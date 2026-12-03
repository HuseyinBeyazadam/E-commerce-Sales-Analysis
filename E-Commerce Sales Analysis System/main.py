import os
import pandas as pd
from function import clean_data, product_revenue_analysis, monthly_revenue_analysis



print("""
                               E-Commerce Sales Analysis
""")

file = input("Enter the File path")

df = pd.read_csv(file, encoding= "latin1")


df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
df["Total"] = df["Quantity"] * df["UnitPrice"]

df.to_csv("Data.csv")

df = pd.read_csv("Data.csv")

df = clean_data(df)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

os.makedirs("graphs", exist_ok=True)

product_revenue_analysis(df)
monthly_revenue_analysis(df)
