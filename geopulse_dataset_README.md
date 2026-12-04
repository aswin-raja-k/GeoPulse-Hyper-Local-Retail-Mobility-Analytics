# GeoPulse Hyper-Local Retail & Mobility Analytics

## Dataset
`madhapur_geopulse_gps_dataset.csv` contains 5,000 simulated GPS observations for 250 fictional devices in the Madhapur, Hyderabad study area.

### Columns
| Column | Description |
|---|---|
| `DeviceID` | Synthetic device identifier (`DEV-0001` … `DEV-0250`) |
| `Latitude` | Simulated latitude in decimal degrees |
| `Longitude` | Simulated longitude in decimal degrees |
| `Timestamp` | Local timestamp in `YYYY-MM-DD HH:MM:SS` format |

## Generate the dataset
Requirements: Python 3.9+ and the packages listed in `requirements.txt`.

```bash
python -m pip install -r requirements.txt
python generate_geopulse_gps.py
```

The script writes `madhapur_geopulse_gps_dataset.csv` in the current directory. A fixed random seed (`42`) makes the output reproducible.

## Generation method and assumptions
- 250 fictional device IDs with 20 observations each (5,000 rows total).
- Seven-day observation window beginning 2026-11-01.
- Coordinates are constrained to a rectangular Madhapur simulation boundary:
  - Latitude: 17.4302–17.4504
  - Longitude: 78.3640–78.3934
- Synthetic hubs and bounded random movement create clustered local paths and occasional longer movements.
- Observations are generated during 06:00–22:00 and sorted chronologically per device.
- This is synthetic data for analytics practice, not actual device tracking or verified road-level GPS data.

## Validation
See [`dataset_validation_report.md`](dataset_validation_report.md) for record counts and checks covering missing values, duplicates, coordinate validity, study-area bounds, timestamp parsing, and per-device chronological order.
