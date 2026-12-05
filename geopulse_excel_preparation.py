import pandas as pd

INPUT_FILE = "madhapur_geopulse_gps_dataset.csv"
OUTPUT_FILE = "madhapur_geopulse_excel_ready.csv"

required_columns = ["DeviceID", "Latitude", "Longitude", "Timestamp"]

df = pd.read_csv(INPUT_FILE)

if list(df.columns) != required_columns:
    raise ValueError(f"Expected columns: {required_columns}; found: {list(df.columns)}")

df["DeviceID"] = df["DeviceID"].astype(str).str.strip()
df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")
df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")

df = df.sort_values(["DeviceID", "Timestamp"], kind="stable").reset_index(drop=True)
df["Timestamp"] = df["Timestamp"].dt.strftime("%Y-%m-%d %H:%M:%S")
df.to_csv(OUTPUT_FILE, index=False)

print("Excel preparation completed.")
print("Rows:", len(df))
print("Unique DeviceIDs:", df["DeviceID"].nunique())
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print("Output:", OUTPUT_FILE)
