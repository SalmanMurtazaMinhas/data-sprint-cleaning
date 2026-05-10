import pandas as pd
from pathlib import Path
DATA_DIR = Path(".")

import_files = [
    "05-import-2021.csv",
    "04-import-2022.csv",
    "01-import-non-oil-classified-by-commodity-and-country-for-2023.csv",
    "import-2024.csv",
    "import-1-2025.csv",
]

export_files = [
    "03-total-export-2019-2022.csv",
    "total-exports-2023.csv",
    "total-export-1-2024.csv",
    "total-export-1-2025.csv",
]

re_export_files = [
    "kingdom-of-bahrain-re-export-non-oil-classified-by-commodity-and-country.csv",
    "re-export-2023.csv",
    "re-export-1-2024.csv",
    "re-export-1-2025.csv",
]


def clean_columns(df):
    df.columns = (
        df.columns
        .str.replace("\n", " ", regex=False)
        .str.replace("\r", " ", regex=False)
        .str.strip()
    )
    return df


def standardize(df, trade_type, file_name):
    df = clean_columns(df)

    rename_map = {
        "Commodity No": "commodity_no",
        "Commodity": "commodity",
        "UN code": "country_code",
        "Country Name": "country",
        "Country": "country",

        "Import Value (BD)": "value_bhd",
        "Import Value (USA $)": "value_usd",
        "Import Weight (KG)": "weight_kg",
        "Import Quantity": "quantity",

        "Export Value (BD)": "value_bhd",
        "Export Value (USA $)": "value_usd",
        "Export Weight (KG)": "weight_kg",
        "Export Quantity": "quantity",

        "قيمة الواردات (دينار بحريني)": "value_bhd",
        "قيمة الواردات (دولار أمريكي)": "value_usd",
        "وزن الواردات (كجم)": "weight_kg",
        "كمية الواردات": "quantity",
        "وحدة القياس": "unit",

        "UM": "unit",
        "Year": "year",
        "Month": "month",
    }

    df = df.rename(columns=rename_map)

    final_cols = [
        "year", "month", "commodity_no", "commodity",
        "country_code", "country", "value_bhd",
        "value_usd", "weight_kg", "quantity", "unit"
    ]

    for col in final_cols:
        if col not in df.columns:
            df[col] = None

    df = df[final_cols].copy()

    df["trade_type"] = trade_type
    df["source_file"] = file_name

    df["commodity_no"] = (
        df["commodity_no"]
        .astype(str)
        .str.replace(".0", "", regex=False)
        .str.replace(r"\D", "", regex=True)
        .str.zfill(8)
    )

    df["commodity"] = df["commodity"].astype(str).str.replace(r"[\n\r]", " ", regex=True).str.strip()
    df["country"] = df["country"].astype(str).str.strip()
    df["country_code"] = df["country_code"].astype(str).str.strip()
    df["unit"] = df["unit"].astype(str).str.strip()

    for col in ["year", "value_bhd", "value_usd", "weight_kg", "quantity"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["hs2"] = df["commodity_no"].str[:2]
    df["hs4"] = df["commodity_no"].str[:4]

    return df


def load_group(files, trade_type):
    cleaned = []

    for file in files:
        print(f"Cleaning {trade_type}: {file}")
        df = pd.read_csv(DATA_DIR / file, low_memory=False)
        df = standardize(df, trade_type, file)
        cleaned.append(df)

    return pd.concat(cleaned, ignore_index=True)


imports = load_group(import_files, "Import")
exports = load_group(export_files, "Export")
re_exports = load_group(re_export_files, "Re-export")

master = pd.concat([imports, exports, re_exports], ignore_index=True)

master = master[master["year"].between(2021, 2025)]

master.to_csv("bahrain_trade_master_clean.csv", index=False, encoding="utf-8-sig")

print("Done!")
print(master["trade_type"].value_counts())
print(master.head())