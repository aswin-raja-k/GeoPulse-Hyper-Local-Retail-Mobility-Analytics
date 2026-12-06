# GeoPulse GPS Generation and Validation Results

**Run date:** 06 December 2026  
**Study area:** Madhapur, Hyderabad, Telangana, India  
**Data type:** Simulated and anonymized GPS-style records

## Generation
- Executed `generate_geopulse_gps.py`.
- Output: `madhapur_geopulse_gps_dataset.csv`.
- Generated 5,000 rows for 250 synthetic DeviceIDs.
- Each device has 20 observations.
- Four columns: DeviceID, Latitude, Longitude, Timestamp.

## Validation
Executed `validate_geopulse_gps.py` against the generated CSV.

| Validation | Result | Status |
|---|---:|---|
| Record count | 5,000 | PASS |
| Exact required columns | True | PASS |
| Unique DeviceIDs | 250 | PASS |
| 20 records per device | True | PASS |
| Missing values | 0 | PASS |
| Exact duplicate rows | 0 | PASS |
| Invalid latitude values | 0 | PASS |
| Invalid longitude values | 0 | PASS |
| Outside simulation bounds | 0 | PASS |
| Unparseable timestamps | 0 | PASS |
| Device-wise timestamps ascending | True | PASS |

**Timestamp range:** 2026-11-01 06:00:00 to 2026-11-07 21:59:00

## Conclusion
**Overall result: ALL CHECKS PASSED.**

The CSV is a synthetic dataset for analytics practice. Coordinates are bounded by a rectangular simulation area and are not verified real-world routes, shop locations, or observations of actual people/devices.
