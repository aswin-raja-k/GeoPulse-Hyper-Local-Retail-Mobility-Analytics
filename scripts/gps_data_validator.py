
import argparse
from pathlib import Path

import pandas as pd


# GeoPulse study area: Madhapur, Hyderabad
LAT_MIN, LAT_MAX = 17.4302, 17.4504
LON_MIN, LON_MAX = 78.3640, 78.3934

# Expected dataset specifications
EXPECTED_RECORDS = 5000
EXPECTED_DEVICES = 250
EXPECTED_RECORDS_PER_DEVICE = 20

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

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # Convert columns to appropriate data types
    df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
    df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")
    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"], errors="coerce"
    )

    # Basic data validation
    total_records = len(df)
    unique_devices = df["DeviceID"].nunique()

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
    valid_devices = df.dropna(
        subset=["DeviceID", "Timestamp"]
    ).copy()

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
        device_report["total_records"].apply(
            lambda count: (
                "EXPECTED"
                if count == EXPECTED_RECORDS_PER_DEVICE
                else "CHECK REQUIRED"
            )
        )
    )

    device_report["timestamp_status"] = (
        device_report["duplicate_timestamps"].apply(
            lambda count: "VALID" if count == 0 else "CHECK REQUIRED"
        )
    )

    # Dataset-level checks
    record_count_status = total_records == EXPECTED_RECORDS
    device_count_status = unique_devices == EXPECTED_DEVICES

    unexpected_devices = (
        device_report["total_records"] != EXPECTED_RECORDS_PER_DEVICE
    ).sum()

    # Display validation results
    print(f"Total records: {total_records}")
    print(f"Unique devices: {unique_devices}")
    print(f"Missing values: {missing_values}")
    print(f"Duplicate rows: {duplicate_rows}")
    print(f"Duplicate device-time pairs: {duplicate_device_time}")
    print(f"Invalid coordinates: {invalid_coordinates}")
    print(f"Outside Madhapur boundary: {outside_madhapur}")
    print(f"Invalid timestamps: {invalid_timestamps}")

    print("\nDataset Specification Check")
    print("-" * 45)
    print(f"Expected records: {EXPECTED_RECORDS}")
    print(f"Record count correct: {record_count_status}")
    print(f"Expected devices: {EXPECTED_DEVICES}")
    print(f"Device count correct: {device_count_status}")
    print(
        f"Expected records per device: "
        f"{EXPECTED_RECORDS_PER_DEVICE}"
    )

    print("\nDevice Activity Summary")
    print("-" * 45)
    print(f"Devices analyzed: {len(device_report)}")
    print(f"Devices with unexpected record counts: {unexpected_devices}")
    print(
        "Devices with duplicate timestamps: "
        f"{(device_report['duplicate_timestamps'] > 0).sum()}"
    )

    # Overall validation status
    all_checks_passed = (
        record_count_status
        and device_count_status
        and missing_values == 0
        and duplicate_rows == 0
        and duplicate_device_time == 0
        and invalid_coordinates == 0
        and outside_madhapur == 0
        and invalid_timestamps == 0
        and unexpected_devices == 0
    )

    print("\nOverall Validation Status")
    print("-" * 45)
    print("ALL CHECKS PASSED" if all_checks_passed else "CHECKS FAILED")

    # Generate output reports
    output_path = Path("outputs")
    output_path.mkdir(exist_ok=True)

    validation_report = pd.DataFrame({
        "Metric": [
            "Total records",
            "Expected records",
            "Unique devices",
            "Expected devices",
            "Missing values",
            "Duplicate rows",
            "Duplicate device-time pairs",
            "Invalid coordinates",
            "Outside Madhapur boundary",
            "Invalid timestamps",
            "Devices with unexpected record counts",
            "Overall validation",
        ],
        "Value": [
            total_records,
            EXPECTED_RECORDS,
            unique_devices,
            EXPECTED_DEVICES,
            missing_values,
            duplicate_rows,
            duplicate_device_time,
            invalid_coordinates,
            outside_madhapur,
            invalid_timestamps,
            unexpected_devices,
            "PASSED" if all_checks_passed else "FAILED",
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

    return all_checks_passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="GeoPulse GPS dataset validation"
    )

    parser.add_argument(
        "file",
        help="Path to GPS CSV dataset",
    )

    args = parser.parse_args()

    validate_gps_data(args.file)