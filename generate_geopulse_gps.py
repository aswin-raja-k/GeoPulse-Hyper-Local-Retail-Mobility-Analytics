"""
GeoPulse Hyper-Local Retail & Mobility Analytics
Generate a reproducible, simulated GPS mobility dataset for Madhapur, Hyderabad.

Output: madhapur_geopulse_gps_dataset.csv
Columns: DeviceID, Latitude, Longitude, Timestamp
No real device, person, or location-tracking data is used.
"""
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
N_DEVICES = 250
RECORDS_PER_DEVICE = 20
START_DATE = "2026-11-01"
DAYS = 7

# Approximate study-area bounding rectangle for this simulation.
LAT_MIN, LAT_MAX = 17.4302, 17.4504
LON_MIN, LON_MAX = 78.3640, 78.3934

def clamp(value, lower, upper):
    return min(max(value, lower), upper)

def generate_dataset(output_path="madhapur_geopulse_gps_dataset.csv"):
    rng = np.random.default_rng(SEED)
    start = pd.Timestamp(START_DATE)
    rows = []

    # Fictional movement hubs inside the study-area rectangle.
    hubs = np.array([
        [17.4365, 78.3765],
        [17.4420, 78.3825],
        [17.4470, 78.3745],
        [17.4390, 78.3880],
        [17.4325, 78.3840],
        [17.4460, 78.3900],
    ])

    for device_no in range(1, N_DEVICES + 1):
        device_id = f"DEV-{device_no:04d}"
        current = hubs[rng.integers(0, len(hubs))].copy()
        # 20 observations per device, distributed over the seven-day window.
        day_indices = np.sort(rng.choice(DAYS, size=RECORDS_PER_DEVICE, replace=True))
        minute_offsets = np.sort(rng.integers(6 * 60, 22 * 60, size=RECORDS_PER_DEVICE))

        previous_timestamp = None
        for day, minute in zip(day_indices, minute_offsets):
            timestamp = start + pd.Timedelta(days=int(day), minutes=int(minute))
            if previous_timestamp is not None and timestamp <= previous_timestamp:
                timestamp = previous_timestamp + pd.Timedelta(minutes=5)
            previous_timestamp = timestamp

            # Most observations are short local movements; occasional hub-to-hub
            # movement represents a longer trip. These are synthetic patterns.
            if rng.random() < 0.18:
                target = hubs[rng.integers(0, len(hubs))]
                current = current + 0.55 * (target - current)
            else:
                current = current + rng.normal(0, [0.0010, 0.0012])
            current[0] = clamp(current[0], LAT_MIN, LAT_MAX)
            current[1] = clamp(current[1], LON_MIN, LON_MAX)

            rows.append({
                "DeviceID": device_id,
                "Latitude": round(float(current[0]), 6),
                "Longitude": round(float(current[1]), 6),
                "Timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            })

    result = pd.DataFrame(rows, columns=["DeviceID", "Latitude", "Longitude", "Timestamp"])
    result = result.sort_values(["DeviceID", "Timestamp"], kind="stable").reset_index(drop=True)
    result.to_csv(output_path, index=False)
    return result

if __name__ == "__main__":
    generated = generate_dataset()
    print(f"Generated {len(generated):,} records for {generated['DeviceID'].nunique()} devices.")
