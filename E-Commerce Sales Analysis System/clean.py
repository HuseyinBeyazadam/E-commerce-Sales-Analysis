import pandas as pd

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