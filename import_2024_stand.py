import pandas as pd

main_df = pd.read_csv("bahrain_trade_master_with_all_machinery_subcategories.csv")
import_2024 = pd.read_csv("import_2024_standardized.csv")

merged_df = pd.concat([main_df, import_2024], ignore_index=True)

merged_df.to_csv("merged_with_2024_imports.csv", index=False)

print("✅ Saved: merged_with_2024_imports.csv")
print("Total rows:", len(merged_df))
print("2024 import rows:", ((merged_df["year"] == 2024) & (merged_df["trade_type"] == "Import")).sum())