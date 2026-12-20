import pandas as pd
df = pd.read_csv("sales.csv",parse_dates=["date"])
print(df.head())
print(df.dtypes)
print(df.isna().sum())
df["revenue"] = (
    df["quantity"] * df["unit_price"]
)
print(df[["date", "quantity", "unit_price", "revenue"]])