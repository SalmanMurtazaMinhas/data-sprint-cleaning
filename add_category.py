# import pandas as pd

# trade_file = "bahrain_trade_master_final.csv"
# hs_file = "HS Code Category.csv"

# df = pd.read_csv(trade_file, low_memory=False)
# hs = pd.read_csv(hs_file)

# df.columns = df.columns.str.strip()
# hs.columns = hs.columns.str.strip()

# df["year"] = df["year"].astype(int)

# df["hs4"] = df["hs4"].astype(str).str.replace(".0", "", regex=False).str.zfill(4)

# hs["hs4"] = (
#     hs["hs_key"]
#     .astype(str)
#     .str.replace("HS-", "", regex=False)
#     .str.strip()
#     .str.zfill(4)
# )

# df = df.merge(
#     hs[["hs4", "Category", "Subcategory"]],
#     on="hs4",
#     how="left"
# )

# df = df.rename(columns={
#     "Category": "category",
#     "Subcategory": "subcategory"
# })

# df["category"] = df["category"].fillna("Other")
# df["subcategory"] = df["subcategory"].fillna("Other")

# df.to_csv("bahrain_trade_master_with_category.csv", index=False, encoding="utf-8-sig")

# print(df.shape)
# print(df[["commodity_no", "hs4", "category", "subcategory"]].head(20))
# print("\nCategory counts:")
# print(df["category"].value_counts().head(20))
# print("\nOther count:")
# print((df["category"] == "Other").sum())

# print("\nDone: bahrain_trade_master_with_category.csv")

import pandas as pd

df = pd.read_csv("final_trade_data.csv")
hs = pd.read_csv("HS Code Category.csv")

# Clean HS file
hs["hs_key"] = (
    hs["hs_key"]
    .astype(str)
    .str.replace("HS-", "", regex=False)
    .str.zfill(4)
)

# Clean df
df["hs4"] = df["hs4"].astype(str).str.zfill(4)

# Create mappings
hs4_category_map = hs.set_index("hs_key")["Category"]
hs4_subcategory_map = hs.set_index("hs_key")["Subcategory"]

# Apply mapping
df["category"] = df["hs4"].map(hs4_category_map)
df["subcategory"] = df["hs4"].map(hs4_subcategory_map)

# Fill missing
df["category"] = df["category"].fillna("Other")
df["subcategory"] = df["subcategory"].fillna("Other")

# Save
df.to_csv("final_trade_data_FIXED.csv", index=False)

print(" Saved: final_trade_data_FIXED.csv")
print(df[["hs4", "category", "subcategory"]].head(10))
print(df["category"].value_counts().head(10))