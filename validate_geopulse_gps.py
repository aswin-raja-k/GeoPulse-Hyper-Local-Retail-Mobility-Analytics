from pathlib import Path
import pandas as pd
import json

CSV_FILE = Path("madhapur_geopulse_gps_dataset.csv")
EXPECTED_COLUMNS = ["DeviceID", "Latitude", "Longitude", "Timestamp"]
LAT_MIN, LAT_MAX = 17.4302, 17.4504
LON_MIN, LON_MAX = 78.3640, 78.3934

df = pd.read_csv(CSV_FILE)
timestamps = pd.to_datetime(df["Timestamp"], errors="coerce")

checks = {
    "record_count": int(len(df)),
    "record_count_is_5000": bool(len(df) == 5000),
    "columns_are_exact": bool(list(df.columns) == EXPECTED_COLUMNS),
    "unique_device_ids": int(df["DeviceID"].nunique()),
    "unique_devices_is_250": bool(df["DeviceID"].nunique() == 250),
    "records_per_device_are_20": bool((df.groupby("DeviceID").size() == 20).all()),
    "missing_values": int(df.isna().sum().sum()),
    "exact_duplicate_rows": int(df.duplicated().sum()),
    "invalid_latitudes": int((~df["Latitude"].between(-90, 90)).sum()),
    "invalid_longitudes": int((~df["Longitude"].between(-180, 180)).sum()),
    "outside_simulation_bounds": int((~df["Latitude"].between(LAT_MIN, LAT_MAX) |
                                      ~df["Longitude"].between(LON_MIN, LON_MAX)).sum()),
    "unparseable_timestamps": int(timestamps.isna().sum()),
    "timestamps_non_decreasing_per_device": bool(
        df.assign(_ts=timestamps).groupby("DeviceID")["_ts"]
          .apply(lambda s: s.is_monotonic_increasing).all()
    ),
    "first_timestamp": str(timestamps.min()),
    "last_timestamp": str(timestamps.max()),
}
checks["all_checks_passed"] = bool(
    checks["record_count_is_5000"]
    and checks["columns_are_exact"]
    and checks["unique_devices_is_250"]
    and checks["records_per_device_are_20"]
    and checks["missing_values"] == 0
    and checks["exact_duplicate_rows"] == 0
    and checks["invalid_latitudes"] == 0
    and checks["invalid_longitudes"] == 0
    and checks["outside_simulation_bounds"] == 0
    and checks["unparseable_timestamps"] == 0
    and checks["timestamps_non_decreasing_per_device"]
)

Path("validation_results.json").write_text(json.dumps(checks, indent=2), encoding="utf-8")
print(json.dumps(checks, indent=2))
if not checks["all_checks_passed"]:
    raise SystemExit("Validation failed")
