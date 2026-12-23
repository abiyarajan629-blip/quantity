"""Retail chips analysis. Requires QVI_data.csv."""

import pandas as pd

df = pd.read_csv("QVI_data.csv")
df["DATE"] = pd.to_datetime(df["DATE"])

print(df.shape)
print(df.isnull().sum())
print(df.describe(include="all"))

for column in ["BRAND", "PACK_SIZE", "LIFESTAGE", "PREMIUM_CUSTOMER"]:
    result = (
        df.groupby(column)
        .agg(
            transactions=("TXN_ID", "count"),
            customers=("LYLTY_CARD_NBR", "nunique"),
            quantity=("PROD_QTY", "sum"),
            sales=("TOT_SALES", "sum"),
            average_sales=("TOT_SALES", "mean"),
        )
        .sort_values("sales", ascending=False)
    )
    print(f"\nSales by {column}")
    print(result)
