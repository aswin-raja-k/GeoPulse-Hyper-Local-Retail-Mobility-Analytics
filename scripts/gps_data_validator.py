
import argparse
from pathlib import Path

import pandas as pd


# GeoPulse study area: Madhapur, Hyderabad
LAT_MIN, LAT_MAX = 17.4302, 17.4504
LON_MIN, LON_MAX = 78.3640, 78.3934

REQUIRED_COLUMNS = [
    "DeviceID",
    "Latitude",
    "Longitude",
    "Timestamp",
]


def validate_gps_data(file_path):
    print("\nGeoPulse GPS Data Validator")
    print("-" * 40)

    df = pd.read_csv(file_path)
    original_rows = len(df)

    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
    df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")
    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"], errors="coerce"
    )

    missing_values = df[REQUIRED_COLUMNS].isna().sum().sum()

    duplicate_rows = df.duplicated().sum()

    duplicate_device_time = df.duplicated(
        subset=["DeviceID", "Timestamp"]
    ).sum()

    invalid_coordinates = (
        ~df["Latitude"].between(-90, 90)
        | ~df["Longitude"].between(-180, 180)
    ).sum()

    outside_madhapur = (
        ~df["Latitude"].between(LAT_MIN, LAT_MAX)
        | ~df["Longitude"].between(LON_MIN, LON_MAX)
    ).sum()

    invalid_timestamps = df["Timestamp"].isna().sum()

    device_counts = df.groupby("DeviceID").size()

    unique_devices = df["DeviceID"].nunique()

    unexpected_devices = (
        (device_counts != 100).sum()
    )

    print(f"Total records: {original_rows}")
    print(f"Unique devices: {unique_devices}")
    print(f"Missing values: {missing_values}")
    print(f"Duplicate rows: {duplicate_rows}")
    print(f"Duplicate device-time pairs: {duplicate_device_time}")
    print(f"Invalid coordinates: {invalid_coordinates}")
    print(f"Outside Madhapur boundary: {outside_madhapur}")
    print(f"Invalid timestamps: {invalid_timestamps}")
    print(f"Devices not having 100 records: {unexpected_devices}")

    report = pd.DataFrame({
        "Metric": [
            "Total records",
            "Unique devices",
            "Missing values",
            "Duplicate rows",
            "Duplicate device-time pairs",
            "Invalid coordinates",
            "Outside Madhapur boundary",
            "Invalid timestamps",
            "Devices not having 100 records",
        ],
        "Value": [
            original_rows,
            unique_devices,
            missing_values,
            duplicate_rows,
            duplicate_device_time,
            invalid_coordinates,
            outside_madhapur,
            invalid_timestamps,
            unexpected_devices,
        ],
    })

    output_path = Path("outputs")
    output_path.mkdir(exist_ok=True)

    report.to_csv(
        output_path / "gps_validation_report.csv",
        index=False,
    )

    print("\nReport saved to outputs/gps_validation_report.csv")
    print("\nValidation completed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Validate GeoPulse GPS dataset"
    )

    parser.add_argument(
        "file",
        help="Path to the GPS CSV dataset",
    )

    args = parser.parse_args()

    validate_gps_data(args.file)