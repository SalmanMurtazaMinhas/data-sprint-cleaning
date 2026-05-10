import pandas as pd

df = pd.read_csv("bahrain_trade_master_clean.csv")

print(df.shape)
print(df["trade_type"].value_counts())
print(df["year"].unique())
print(df.isna().sum().sort_values(ascending=False).head(10))