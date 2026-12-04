# GeoPulse GPS Dataset Validation Report

## Dataset inspected
`madhapur_geopulse_gps_dataset.csv`

## Generation summary
- Study area: Madhapur, Hyderabad, Telangana, India (simulated bounding rectangle)
- Records: 5,000
- Unique simulated devices: 250
- Records per device: 20–20
- Observation period: 2026-11-01 06:00:00 to 2026-11-07 21:59:00
- Columns: `DeviceID`, `Latitude`, `Longitude`, `Timestamp`

## Validation results

| Check | Result | Status |
|---|---:|---|
| Minimum record requirement (5,000) | 5,000 | PASS |
| Unique devices (250 planned) | 250 | PASS |
| Missing values | 0 | PASS |
| Exact duplicate rows | 0 | PASS |
| Invalid latitude values | 0 | PASS |
| Invalid longitude values | 0 | PASS |
| Coordinates outside study-area bounds | 0 | PASS |
| Unparseable timestamps | 0 | PASS |
| Per-device timestamps non-decreasing | True | PASS |

## Coordinate bounds used
- Latitude: 17.4302 to 17.4504
- Longitude: 78.364 to 78.3934

These bounds are a rectangular simulation boundary selected to represent the Madhapur study area. They are not a claim that every point corresponds to a verified road, shop, or real GPS observation.

## Timestamp and movement assumptions
- Seven calendar days beginning 1 November 2026.
- Each synthetic device has 20 observations, with observations placed between 06:00 and 22:00.
- Each device's records are sorted chronologically.
- Small coordinate changes represent local movement; occasional movement toward another synthetic hub represents a longer trip.
- All IDs and coordinates are synthetic. No real people or devices are tracked.

## Conclusion
All listed automated checks passed for the generated CSV. The dataset is suitable as a simulated input for downstream Excel preparation, SQL exercises, and spatial-analysis prototyping. It should not be represented as real-world observed mobility data.


## Note about the CSV originally attached in this chat
The originally uploaded file `GeoPulse_Madhapur_5000(1).csv` was also inspected. It contained 5,000 rows and 50 unique devices, spanning 2026-11-01 06:04:00 to 2026-11-05 12:07:00. It had 0 missing values and 0 exact duplicate rows. Although its row count and four-column structure were correct, it did not meet the 250-device, seven-day specification. The CSV delivered in this package is the regenerated version aligned to those requirements.
