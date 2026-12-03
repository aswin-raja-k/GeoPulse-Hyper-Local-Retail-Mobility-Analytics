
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
    print("-" * 45)

    df = pd.read_csv(file_path)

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

    total_records = len(df)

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

    # Device-level activity analysis
    valid_devices = df.dropna(subset=["DeviceID", "Timestamp"]).copy()

    device_report = (
        valid_devices.groupby("DeviceID")
        .agg(
            total_records=("Timestamp", "size"),
            first_record=("Timestamp", "min"),
            last_record=("Timestamp", "max"),
            unique_timestamps=("Timestamp", "nunique"),
        )
        .reset_index()
    )

    device_report["duplicate_timestamps"] = (
        device_report["total_records"]
        - device_report["unique_timestamps"]
    )

    device_report["record_count_status"] = (
        device_report["total_records"]
        .apply(lambda count: "EXPECTED" if count == 100 else "CHECK REQUIRED")
    )

    device_report["timestamp_status"] = (
        device_report["duplicate_timestamps"]
        .apply(lambda count: "VALID" if count == 0 else "CHECK REQUIRED")
    )

    unique_devices = df["DeviceID"].nunique()

    print(f"Total records: {total_records}")
    print(f"Unique devices: {unique_devices}")
    print(f"Missing values: {missing_values}")
    print(f"Duplicate rows: {duplicate_rows}")
    print(f"Duplicate device-time pairs: {duplicate_device_time}")
    print(f"Invalid coordinates: {invalid_coordinates}")
    print(f"Outside Madhapur boundary: {outside_madhapur}")
    print(f"Invalid timestamps: {invalid_timestamps}")

    print("\nDevice Activity Summary")
    print("-" * 45)
    print(f"Devices analyzed: {len(device_report)}")
    print(
        "Devices with unexpected record counts: "
        f"{(device_report['total_records'] != 100).sum()}"
    )
    print(
        "Devices with duplicate timestamps: "
        f"{(device_report['duplicate_timestamps'] > 0).sum()}"
    )

    output_path = Path("outputs")
    output_path.mkdir(exist_ok=True)

    validation_report = pd.DataFrame({
        "Metric": [
            "Total records",
            "Unique devices",
            "Missing values",
            "Duplicate rows",
            "Duplicate device-time pairs",
            "Invalid coordinates",
            "Outside Madhapur boundary",
            "Invalid timestamps",
        ],
        "Value": [
            total_records,
            unique_devices,
            missing_values,
            duplicate_rows,
            duplicate_device_time,
            invalid_coordinates,
            outside_madhapur,
            invalid_timestamps,
        ],
    })

    validation_report.to_csv(
        output_path / "gps_validation_report.csv",
        index=False,
    )

    device_report.to_csv(
        output_path / "device_activity_report.csv",
        index=False,
    )

    print("\nReports generated:")
    print("- outputs/gps_validation_report.csv")
    print("- outputs/device_activity_report.csv")
    print("\nValidation completed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="GeoPulse GPS dataset validation"
    )
    parser.add_argument("file", help="Path to GPS CSV dataset")
    args = parser.parse_args()

    validate_gps_data(args.file)