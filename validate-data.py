# # import pandas as pd
# # from pathlib import Path

# # DATA_DIR = Path(".")

# # final = pd.read_csv("bahrain_trade_master_final.csv")

# # files = [
# #     # Imports
# #     "05-import-2021.csv",
# #     "04-import-2022.csv",
# #     "01-import-non-oil-classified-by-commodity-and-country-for-2023.csv",
# #     "import-2024.csv",
# #     "import-1-2025.csv",

# #     # Exports
# #     "03-total-export-2019-2022.csv",
# #     "total-exports-2023.csv",
# #     "total-export-1-2024.csv",
# #     "total-export-1-2025.csv",

# #     # Re-exports
# #     "kingdom-of-bahrain-re-export-non-oil-classified-by-commodity-and-country.csv",
# #     "re-export-2023.csv",
# #     "re-export-1-2024.csv",
# #     "re-export-1-2025.csv",
# # ]

# # total_rows_original = 0

# # print("\n Checking original files...\n")

# # for file in files:
# #     try:
# #         df = pd.read_csv(DATA_DIR / file, low_memory=False)
# #         rows = len(df)
# #         total_rows_original += rows
# #         print(f"{file}: {rows} rows")
# #     except Exception as e:
# #         print(f"{file}: ERROR → {e}")

# # print("\n TOTAL ORIGINAL ROWS:", total_rows_original)
# # print(" FINAL DATASET ROWS:", len(final))

# # print("\n Difference (original - final):", total_rows_original - len(final))


# # # Check source_file coverage
# # print("\n Checking file coverage in final dataset...\n")
# # print(final["source_file"].value_counts())


# # # Check duplicates
# # duplicates = final.duplicated().sum()
# # print("\n Duplicate rows:", duplicates)


# # # Check negative values
# # neg_values = (final["value_bhd"] < 0).sum()
# # print(" Negative values:", neg_values)


# # # Check key fields
# # print("\n Null check after cleaning:\n")
# # print(final.isna().sum().sort_values(ascending=False).head(10))

# import pandas as pd

# df = pd.read_csv("bahrain_trade_master_with_all_machinery_subcategories.csv")

# df["hs2"] = df["hs2"].astype(str).str.zfill(2)
# df["hs4"] = df["hs4"].astype(str).str.zfill(4)

# print("Total rows:", len(df))
# print("HS84 rows:", (df["hs2"] == "84").sum())
# print("HS85 rows:", (df["hs2"] == "85").sum())
# print("Machinery / Electrical rows:", df["hs2"].isin(["84", "85"]).sum())
# print("Non-machinery rows:", (~df["hs2"].isin(["84", "85"])).sum())

# print("\nMachinery sample:")
# print(df[df["hs2"].isin(["84", "85"])][[
#     "commodity_no", "hs2", "hs4", "new_subcategory", "sub_subcategory"
# ]].head(20))

# print("\nNon-machinery unique values:")
# print(df[~df["hs2"].isin(["84", "85"])]["new_subcategory"].unique())

# import pandas as pd

# df = pd.read_csv("final_trade_data.csv")

# print("Unique month values:")
# print(sorted(df["month"].dropna().astype(str).unique()))

# print("\nRows by year/month/trade type:")
# check = (
#     df[df["category"] == "Machinery / Electrical"]
#     .groupby(["year", "month", "trade_type"])
#     .size()
#     .reset_index(name="row_count")
#     .sort_values(["year", "month", "trade_type"])
# )

# print(check.to_string(index=False))

# print("\nValue by year/month/trade type:")
# value_check = (
#     df[df["category"] == "Machinery / Electrical"]
#     .groupby(["year", "month", "trade_type"])["value_bhd"]
#     .sum()
#     .reset_index()
#     .sort_values(["year", "month", "trade_type"])
# )

# print(value_check.to_string(index=False))

import pandas as pd
import re

df = pd.read_csv("final_trade_data.csv")

# CLEEAN MONTH COLUMN
df["month"] = df["month"].astype(str)

# remove leading numbers
df["month"] = df["month"].str.replace(
    r"^\d+\s*",
    "",
    regex=True
)

# fix typo
df["month"] = df["month"].replace({
    "Occtober": "October"
})

# trim spacess 
df["month"] = df["month"].str.strip()

# CREATE MONTH NUMBER
month_order = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

df["month_number"] = df["month"].map(month_order)

# VALIDATE
print("\nUnique months after cleaning:")
print(sorted(df["month"].unique()))

print("\nMissing month_number rows:")
print(df[df["month_number"].isna()][["year", "month"]].drop_duplicates())

# SAVE
df.to_csv(
    "final_trade_data_CLEAN_MONTHS.csv",
    index=False
)

print("\n✅ Saved: final_trade_data_CLEAN_MONTHS.csv")