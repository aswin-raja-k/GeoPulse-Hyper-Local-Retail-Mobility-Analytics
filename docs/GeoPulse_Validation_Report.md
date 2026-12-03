# GeoPulse GPS Dataset – Data Quality Validation Report

- Source file: `GeoPulse_Madhapur_5000.csv`
- Rows inspected: 5,000
- Required columns present: DeviceID, Latitude, Longitude, Timestamp
- Unique DeviceIDs: 50
- Missing values by column: DeviceID=0; Latitude=0; Longitude=0; Timestamp=0
- Blank DeviceIDs: 0
- Exact duplicate rows: 0
- Duplicate DeviceID + Timestamp pairs: 0
- Latitude range observed: 17.430200 to 17.450400
- Longitude range observed: 78.364000 to 78.393400
- Latitude values outside [-90, 90] or missing: 0
- Longitude values outside [-180, 180] or missing: 0
- Timestamps successfully parsed: 5,000 / 5,000
- Invalid/unparseable timestamps: 0
- Timestamp range: 2026-11-01 06:04:00 to 2026-11-05 12:07:00
- Equal observation counts per device: Yes

## Result

All 5,000 rows passed the required-value, global coordinate-range, and timestamp-parse checks. No exact duplicate rows were detected. No repeated DeviceID+Timestamp pairs were detected. No records were removed. The cleaned CSV standardizes Timestamp to `YYYY-MM-DD HH:MM:SS` and stores it as an Excel date/time value in the workbook.

## Scope note

Latitude/longitude were validated against valid global geographic ranges, not a narrow Madhapur geofence. A location-specific boundary check requires an approved geofence from the project owner. Repeated DeviceIDs are expected because each device can produce many observations. Repeated timestamps alone are not treated as duplicate rows.