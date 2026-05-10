# import pandas as pd

# INPUT_FILE = "bahrain_trade_master_clean.csv"
# OUTPUT_FILE = "bahrain_trade_master_final.csv"

# df = pd.read_csv(INPUT_FILE)

# # Fix typo from cleaning script
# df = df.rename(columns={"sayear": "year"})

# # Show current status
# print("Before cleaning:")
# print(df.shape)
# print(df.isna().sum().sort_values(ascending=False).head(10))

# # Fill missing values safely
# df["commodity"] = df["commodity"].fillna("Unknown Commodity")
# df["unit"] = df["unit"].fillna("Unknown Unit")
# df["country_code"] = df["country_code"].fillna("N/A")

# # Add data quality flag
# df["data_quality"] = "Clean"

# df.loc[
#     (df["commodity"] == "Unknown Commodity") |
#     (df["unit"] == "Unknown Unit") |
#     (df["country_code"] == "N/A"),
#     "data_quality"
# ] = "Needs Review"

# # Save final file
# df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

# print("\nAfter cleaning:")
# print(df.shape)
# print(df.isna().sum().sort_values(ascending=False).head(10))
# print(df["trade_type"].value_counts())
# print(df["data_quality"].value_counts())

# print(f"\nSaved final clean file as: {OUTPUT_FILE}")

import pandas as pd

df = pd.read_csv("bahrain_trade_master_with_machinery_subcategories.csv")

# Make hs2 and hs4 strings again
df["hs2"] = df["hs2"].astype(str).str.zfill(2)
df["hs4"] = df["hs4"].astype(str).str.zfill(4)

# Check HS85 rows
print(df[df["hs2"] == "85"][[
    "commodity_no",
    "hs4",
    "new_subcategory",
    "sub_subcategory"
]].head(20))

# Check non-HS85 rows
print(df[df["hs2"] != "85"]["new_subcategory"].unique())

# Extra validation
print("Total rows:", len(df))
print("HS85 rows:", (df["hs2"] == "85").sum())
print("Non-HS85 rows:", (df["hs2"] != "85").sum())