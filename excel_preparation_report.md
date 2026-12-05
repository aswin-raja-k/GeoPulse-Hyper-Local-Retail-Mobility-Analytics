# GeoPulse – Excel Data Preparation Report

**Date:** 05 December 2026  
**Project:** GeoPulse Hyper-Local Retail & Mobility Analytics  
**Study area:** Madhapur, Hyderabad, Telangana  
**Input:** `madhapur_geopulse_gps_dataset.csv`

## Objective
Prepare an Excel-friendly copy of the simulated GPS dataset for review and later SQL/spatial analysis, while keeping the original source CSV unchanged.

## Preparation performed
- Checked that the input contains the four required columns: `DeviceID`, `Latitude`, `Longitude`, and `Timestamp`.
- Removed leading/trailing whitespace from DeviceID values.
- Converted latitude and longitude to numeric values.
- Parsed timestamps into a consistent date-time format.
- Sorted records by DeviceID and Timestamp.
- Exported an Excel-friendly CSV and an Excel workbook with a preparation summary.

## Results
| Check | Result |
|---|---:|
| Total records | 5000 |
| Unique DeviceIDs | 250 |
| Columns | 4 |
| Missing values after preparation | 0 |
| Duplicate rows | 0 |
| Invalid latitude values | 0 |
| Invalid longitude values | 0 |
| Unparseable timestamps | 0 |

## Output files
- `madhapur_geopulse_excel_ready.csv`
- `madhapur_geopulse_excel_preparation.xlsx`
- `geopulse_excel_preparation.py`

## Notes
The original GPS dataset was not overwritten. The records are simulated and anonymized; they are not real observations of people or devices. The prepared outputs retain the four required columns.
