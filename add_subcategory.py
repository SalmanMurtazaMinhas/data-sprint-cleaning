# import pandas as pd

# df = pd.read_csv("bahrain_trade_master_with_category.csv")

# df["commodity_no"] = df["commodity_no"].astype(str).str.zfill(8)
# df["hs2"] = df["commodity_no"].str[:2]
# df["hs4"] = df["commodity_no"].str[:4]
# df["hs6"] = df["commodity_no"].str[:6]
# df["hs8"] = df["commodity_no"].str[:8]

# def map_machinery_subcategory(hs4):
#     mapping = {
#         # HS84 Mechanical Machinery
#         "8401": "Nuclear Reactors & Parts",
#         "8402": "Steam Boilers",
#         "8403": "Central Heating Boilers",
#         "8404": "Boiler Auxiliary Plant",
#         "8405": "Gas Generators",
#         "8406": "Steam Turbines",
#         "8407": "Spark-Ignition Engines",
#         "8408": "Diesel Engines",
#         "8409": "Engine Parts",
#         "8410": "Hydraulic Turbines",
#         "8411": "Turbojets & Gas Turbines",
#         "8412": "Other Engines & Motors",
#         "8413": "Pumps",
#         "8414": "Air Pumps & Compressors",
#         "8415": "Air Conditioning Machines",
#         "8416": "Furnace Burners",
#         "8417": "Industrial Furnaces & Ovens",
#         "8418": "Refrigerators & Freezers",
#         "8419": "Heating & Cooling Machinery",
#         "8420": "Calendering Machines",
#         "8421": "Filtering & Purifying Machinery",
#         "8422": "Dishwashing & Packing Machines",
#         "8423": "Weighing Machinery",
#         "8424": "Spraying Machinery",
#         "8425": "Pulley Tackle & Hoists",
#         "8426": "Cranes & Derricks",
#         "8427": "Forklift Trucks",
#         "8428": "Lifting & Handling Machinery",
#         "8429": "Bulldozers & Excavators",
#         "8430": "Drilling & Boring Machinery",
#         "8431": "Parts for Heavy Machinery",
#         "8432": "Agricultural Machinery",
#         "8433": "Harvesting Machinery",
#         "8434": "Dairy Machinery",
#         "8435": "Presses & Crushers",
#         "8436": "Agricultural / Poultry Machinery",
#         "8437": "Seed & Grain Processing Machinery",
#         "8438": "Food Processing Machinery",
#         "8439": "Paper Making Machinery",
#         "8440": "Bookbinding Machinery",
#         "8441": "Paper Cutting Machinery",
#         "8442": "Printing Components",
#         "8443": "Printing Machinery",
#         "8444": "Textile Extruding Machines",
#         "8445": "Textile Preparing Machines",
#         "8446": "Weaving Machines",
#         "8447": "Knitting Machines",
#         "8448": "Textile Machinery Parts",
#         "8449": "Felt / Nonwoven Machinery",
#         "8450": "Washing Machines",
#         "8451": "Laundry / Dry-Cleaning Machinery",
#         "8452": "Sewing Machines",
#         "8453": "Leather Machinery",
#         "8454": "Foundry Machinery",
#         "8455": "Metal-Rolling Mills",
#         "8456": "Laser / Water-Jet Machine Tools",
#         "8457": "Machining Centres",
#         "8458": "Lathes",
#         "8459": "Drilling / Boring Machines",
#         "8460": "Grinding / Polishing Machines",
#         "8461": "Planing / Shaping Machines",
#         "8462": "Metal Forming Machines",
#         "8463": "Other Metalworking Machines",
#         "8464": "Stone / Ceramic Working Machines",
#         "8465": "Woodworking Machines",
#         "8466": "Machine Tool Parts",
#         "8467": "Hand Tools",
#         "8468": "Welding / Soldering Appliances",
#         "8469": "Typewriters",
#         "8470": "Calculating Machines",
#         "8471": "Computers & Data Processing Machines",
#         "8472": "Office Machines",
#         "8473": "Computer / Office Machine Parts",
#         "8474": "Mineral Processing Machinery",
#         "8475": "Glass Working Machines",
#         "8476": "Vending Machines",
#         "8477": "Rubber / Plastic Machinery",
#         "8478": "Tobacco Machinery",
#         "8479": "Special Purpose Machinery",
#         "8480": "Moulding Boxes & Moulds",
#         "8481": "Valves",
#         "8482": "Ball / Roller Bearings",
#         "8483": "Transmission Shafts & Gears",
#         "8484": "Gaskets",
#         "8485": "Additive Manufacturing Machines",
#         "8486": "Semiconductor Manufacturing Machines",
#         "8487": "Machinery Parts",

#         # HS85 Electrical Machinery
#         "8501": "Electric Motors & Generators",
#         "8502": "Generating Sets & Rotary Converters",
#         "8503": "Parts for Motors & Generators",
#         "8504": "Transformers & Power Supplies",
#         "8505": "Magnets & Electromagnetic Devices",
#         "8506": "Primary Batteries",
#         "8507": "Electric Accumulators / Rechargeable Batteries",
#         "8508": "Vacuum Cleaners",
#         "8509": "Domestic Electrical Appliances",
#         "8510": "Shavers & Hair Clippers",
#         "8511": "Vehicle Electrical Ignition Equipment",
#         "8512": "Vehicle Lighting & Signalling Equipment",
#         "8513": "Portable Electric Lamps",
#         "8514": "Industrial Furnaces & Ovens",
#         "8515": "Welding & Soldering Equipment",
#         "8516": "Electric Heating & Household Appliances",
#         "8517": "Telecom & Connectivity Equipment",
#         "8518": "Audio Equipment",
#         "8519": "Sound Recording / Reproducing Equipment",
#         "8521": "Video Recording / Reproducing Equipment",
#         "8522": "Parts for Audio / Video Equipment",
#         "8523": "Data Storage Media",
#         "8525": "Broadcasting & Cameras",
#         "8526": "Radar / Navigation / Remote Control Equipment",
#         "8527": "Radio Receivers",
#         "8528": "Displays, Monitors & TVs",
#         "8529": "Parts for Broadcasting / Displays",
#         "8530": "Railway / Traffic Signalling Equipment",
#         "8531": "Electric Sound / Visual Signalling Equipment",
#         "8532": "Electrical Capacitors",
#         "8533": "Electrical Resistors",
#         "8534": "Printed Circuits",
#         "8535": "High Voltage Electrical Apparatus",
#         "8536": "Switches, Relays, Plugs & Connectors",
#         "8537": "Control Panels & Distribution Boards",
#         "8538": "Parts for Switches / Control Boards",
#         "8539": "Lamps & Lighting Equipment",
#         "8540": "Thermionic / Cathode Tubes",
#         "8541": "Semiconductors & Solar Cells",
#         "8542": "Electronic Integrated Circuits",
#         "8543": "Specialized Electrical Machines",
#         "8544": "Insulated Wires, Cables & Optical Fibres",
#         "8545": "Carbon Electrodes & Electrical Carbon",
#         "8546": "Electrical Insulators",
#         "8547": "Insulating Fittings",
#         "8548": "Electrical Parts / Battery Waste",
#         "8549": "Electrical & Electronic Waste",
#     }

#     return mapping.get(hs4, "Other Machinery / Electrical")

# df["new_subcategory"] = "Not Machinery / Electrical"
# df["sub_subcategory"] = "Not Machinery / Electrical"

# mask = df["hs2"].isin(["84", "85"])

# df.loc[mask, "new_subcategory"] = df.loc[mask, "hs4"].apply(map_machinery_subcategory)
# df.loc[mask, "sub_subcategory"] = (
#     df.loc[mask, "commodity"]
#     .astype(str)
#     .str.strip()
#     .str.title()
# )

# output_file = "bahrain_trade_master_with_all_machinery_subcategories.csv"
# df.to_csv(output_file, index=False)

# print(f" Saved as: {output_file}")
# print("Total rows:", len(df))
# print("Machinery / Electrical rows mapped:", mask.sum())
# print("Non-machinery rows kept:", (~mask).sum())
# print(df[["commodity_no", "hs2", "hs4", "new_subcategory", "sub_subcategory"]].head(20))

import pandas as pd

df = pd.read_csv("merged_with_2024_imports.csv")

# Clean HS
df["commodity_no"] = (
    df["commodity_no"]
    .astype(str)
    .str.replace(".0", "", regex=False)
    .str.zfill(8)
)

df["hs2"] = df["commodity_no"].str[:2]
df["hs4"] = df["commodity_no"].str[:4]
df["hs6"] = df["commodity_no"].str[:6]
df["hs8"] = df["commodity_no"].str[:8]


def map_machinery_subcategory(hs4):
    mapping = {
        
        # HS84 Mechanical Machinery
        "8401": "Nuclear Reactors & Parts",
        "8402": "Steam Boilers",
        "8403": "Central Heating Boilers",
        "8404": "Boiler Auxiliary Plant",
        "8405": "Gas Generators",
        "8406": "Steam Turbines",
        "8407": "Spark-Ignition Engines",
        "8408": "Diesel Engines",
        "8409": "Engine Parts",
        "8410": "Hydraulic Turbines",
        "8411": "Turbojets & Gas Turbines",
        "8412": "Other Engines & Motors",
        "8413": "Pumps",
        "8414": "Air Pumps & Compressors",
        "8415": "Air Conditioning Machines",
        "8416": "Furnace Burners",
        "8417": "Industrial Furnaces & Ovens",
        "8418": "Refrigerators & Freezers",
        "8419": "Heating & Cooling Machinery",
        "8420": "Calendering Machines",
        "8421": "Filtering & Purifying Machinery",
        "8422": "Dishwashing & Packing Machines",
        "8423": "Weighing Machinery",
        "8424": "Spraying Machinery",
        "8425": "Pulley Tackle & Hoists",
        "8426": "Cranes & Derricks",
        "8427": "Forklift Trucks",
        "8428": "Lifting & Handling Machinery",
        "8429": "Bulldozers & Excavators",
        "8430": "Drilling & Boring Machinery",
        "8431": "Parts for Heavy Machinery",
        "8432": "Agricultural Machinery",
        "8433": "Harvesting Machinery",
        "8434": "Dairy Machinery",
        "8435": "Presses & Crushers",
        "8436": "Agricultural / Poultry Machinery",
        "8437": "Seed & Grain Processing Machinery",
        "8438": "Food Processing Machinery",
        "8439": "Paper Making Machinery",
        "8440": "Bookbinding Machinery",
        "8441": "Paper Cutting Machinery",
        "8442": "Printing Components",
        "8443": "Printing Machinery",
        "8444": "Textile Extruding Machines",
        "8445": "Textile Preparing Machines",
        "8446": "Weaving Machines",
        "8447": "Knitting Machines",
        "8448": "Textile Machinery Parts",
        "8449": "Felt / Nonwoven Machinery",
        "8450": "Washing Machines",
        "8451": "Laundry / Dry-Cleaning Machinery",
        "8452": "Sewing Machines",
        "8453": "Leather Machinery",
        "8454": "Foundry Machinery",
        "8455": "Metal-Rolling Mills",
        "8456": "Laser / Water-Jet Machine Tools",
        "8457": "Machining Centres",
        "8458": "Lathes",
        "8459": "Drilling / Boring Machines",
        "8460": "Grinding / Polishing Machines",
        "8461": "Planing / Shaping Machines",
        "8462": "Metal Forming Machines",
        "8463": "Other Metalworking Machines",
        "8464": "Stone / Ceramic Working Machines",
        "8465": "Woodworking Machines",
        "8466": "Machine Tool Parts",
        "8467": "Hand Tools",
        "8468": "Welding / Soldering Appliances",
        "8469": "Typewriters",
        "8470": "Calculating Machines",
        "8471": "Computers & Data Processing Machines",
        "8472": "Office Machines",
        "8473": "Computer / Office Machine Parts",
        "8474": "Mineral Processing Machinery",
        "8475": "Glass Working Machines",
        "8476": "Vending Machines",
        "8477": "Rubber / Plastic Machinery",
        "8478": "Tobacco Machinery",
        "8479": "Special Purpose Machinery",
        "8480": "Moulding Boxes & Moulds",
        "8481": "Valves",
        "8482": "Ball / Roller Bearings",
        "8483": "Transmission Shafts & Gears",
        "8484": "Gaskets",
        "8485": "Additive Manufacturing Machines",
        "8486": "Semiconductor Manufacturing Machines",
        "8487": "Machinery Parts",

        # HS85 Electrical Machinery
        "8501": "Electric Motors & Generators",
        "8502": "Generating Sets & Rotary Converters",
        "8503": "Parts for Motors & Generators",
        "8504": "Transformers & Power Supplies",
        "8505": "Magnets & Electromagnetic Devices",
        "8506": "Primary Batteries",
        "8507": "Electric Accumulators / Rechargeable Batteries",
        "8508": "Vacuum Cleaners",
        "8509": "Domestic Electrical Appliances",
        "8510": "Shavers & Hair Clippers",
        "8511": "Vehicle Electrical Ignition Equipment",
        "8512": "Vehicle Lighting & Signalling Equipment",
        "8513": "Portable Electric Lamps",
        "8514": "Industrial Furnaces & Ovens",
        "8515": "Welding & Soldering Equipment",
        "8516": "Electric Heating & Household Appliances",
        "8517": "Telecom & Connectivity Equipment",
        "8518": "Audio Equipment",
        "8519": "Sound Recording / Reproducing Equipment",
        "8521": "Video Recording / Reproducing Equipment",
        "8522": "Parts for Audio / Video Equipment",
        "8523": "Data Storage Media",
        "8525": "Broadcasting & Cameras",
        "8526": "Radar / Navigation / Remote Control Equipment",
        "8527": "Radio Receivers",
        "8528": "Displays, Monitors & TVs",
        "8529": "Parts for Broadcasting / Displays",
        "8530": "Railway / Traffic Signalling Equipment",
        "8531": "Electric Sound / Visual Signalling Equipment",
        "8532": "Electrical Capacitors",
        "8533": "Electrical Resistors",
        "8534": "Printed Circuits",
        "8535": "High Voltage Electrical Apparatus",
        "8536": "Switches, Relays, Plugs & Connectors",
        "8537": "Control Panels & Distribution Boards",
        "8538": "Parts for Switches / Control Boards",
        "8539": "Lamps & Lighting Equipment",
        "8540": "Thermionic / Cathode Tubes",
        "8541": "Semiconductors & Solar Cells",
        "8542": "Electronic Integrated Circuits",
        "8543": "Specialized Electrical Machines",
        "8544": "Insulated Wires, Cables & Optical Fibres",
        "8545": "Carbon Electrodes & Electrical Carbon",
        "8546": "Electrical Insulators",
        "8547": "Insulating Fittings",
        "8548": "Electrical Parts / Battery Waste",
        "8549": "Electrical & Electronic Waste",
    }
    return mapping.get(hs4, "Other Machinery / Electrical")

# Reset
df["new_subcategory"] = "Not Machinery / Electrical"
df["sub_subcategory"] = "Not Machinery / Electrical"

# Apply mapping
mask = df["hs2"].isin(["84", "85"])

df.loc[mask, "new_subcategory"] = df.loc[mask, "hs4"].apply(map_machinery_subcategory)
df.loc[mask, "sub_subcategory"] = (
    df.loc[mask, "commodity"]
    .astype(str)
    .str.strip()
    .str.title()
)

# Save final
df.to_csv("final_trade_data_with_2024_imports_mapped.csv", index=False)

# Validation
print(" Saved: final_trade_data_with_2024_imports_mapped.csv")
print("Total rows:", len(df))
print("HS84 rows:", (df["hs2"] == "84").sum())
print("HS85 rows:", (df["hs2"] == "85").sum())
print("2024 mapped rows:", ((df["year"] == 2024) & df["hs2"].isin(["84","85"])).sum())