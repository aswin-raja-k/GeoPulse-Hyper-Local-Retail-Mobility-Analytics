
# GeoPulse Week 2 — GPS Dataset Review

**Review Date:** 29 November 2026
**Dataset:** GeoPulse_Madhapur_5000.xlsx
**Source:** Prasuna — GPS Data Generation
**Review Status:** PASS

## Dataset Overview

- Total records: 5,000
- Unique devices: 50
- Records per device: 100
- Columns: DeviceID, Latitude, Longitude, Timestamp
- Dataset type: Simulated GPS data
- Timestamp range: 1 November 2026 – 5 November 2026

## Validation Results

| Check | Result |
|---|---|
| Missing values | 0 |
| Duplicate records | 0 |
| Duplicate DeviceID–Timestamp pairs | 0 |
| Device count | 50 |
| Records per device | 100 each |
| Latitude range | 17.4302 – 17.4504 |
| Longitude range | 78.3640 – 78.3934 |
| Valid geographic coordinate ranges | PASS |
| Timestamp ordering per device | PASS |

## Conclusion

The generated dataset passed the reviewed structural and data-quality checks and is suitable for the next stage of the GeoPulse workflow.

The dataset is simulated and must not be represented as real-world GPS tracking data.

## Next Stage

1. Excel cleaning and validation
2. SQL data import and analysis
3. Spatial analysis using PostgreSQL/PostGIS
4. Mobility visualization and dashboard development