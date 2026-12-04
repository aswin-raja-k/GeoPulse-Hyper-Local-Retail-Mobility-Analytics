# GeoPulse GPS Dataset – Cleaning and Preparation Steps

1. Loaded the provided CSV and confirmed the four required columns: DeviceID, Latitude, Longitude, Timestamp.
2. Preserved the original source file and used a separate working copy.
3. Trimmed surrounding whitespace from DeviceID values.
4. Converted Latitude and Longitude to numeric values; values that cannot be converted are flagged as invalid/missing.
5. Parsed Timestamp values as date/time; unparseable values are flagged.
6. Checked required fields for missing values and blank DeviceIDs.
7. Checked Latitude against -90 to +90 and Longitude against -180 to +180.
8. Checked exact duplicate records and repeated DeviceID + Timestamp pairs separately.
9. Standardized Timestamp to YYYY-MM-DD HH:MM:SS for CSV export and Excel date/time formatting in the workbook.
10. Kept all rows because validation found no required-field, coordinate-range, or timestamp parsing failures; no exact duplicates were detected.
11. Added workbook filters, frozen header rows, number formats, and Excel data-validation rules for future entries.

## MySQL import notes
- Suggested types: DeviceID VARCHAR(50), Latitude DECIMAL(9,6), Longitude DECIMAL(9,6), Timestamp DATETIME.
- Keep DeviceID as text. Do not use DeviceID alone as a primary key because it repeats for multiple observations.
- Define a separate observation ID or approved composite key only after confirming the source system's uniqueness rules.
****
