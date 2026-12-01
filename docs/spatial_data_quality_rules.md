
# GeoPulse — Spatial Data Quality Rules

## Purpose
Define quality checks for GPS data before spatial analysis to ensure reliable results.

## 1. Required Columns
- DeviceID
- Latitude
- Longitude
- Timestamp

## 2. Missing Value Checks
- DeviceID must not be empty.
- Latitude and Longitude must not be NULL.
- Timestamp must be present.

## 3. Coordinate Validation
- Latitude must be between -90 and 90.
- Longitude must be between -180 and 180.
- Coordinates must fall within the defined Madhapur study area.

## 4. Timestamp Validation
- Timestamp must follow a consistent date-time format.
- Records should be chronologically ordered per device.
- Invalid or future timestamps should be flagged for review.

## 5. Duplicate Validation
- Check duplicate complete records.
- Check duplicate DeviceID and Timestamp combinations.

## 6. Device Validation
- DeviceID must follow a consistent format.
- Records must be associated with valid device identifiers.

## 7. Spatial Validation
- GPS points must be converted into valid spatial geometries.
- Spatial reference system must be EPSG:4326.
- Invalid geometries must be identified before spatial operations.

## 8. Quality Reporting
Record:
- Total records
- Missing values
- Duplicate records
- Invalid coordinates
- Invalid timestamps
- Valid records

## 9. Workflow
GPS Generation → Data Cleaning → Quality Validation → SQL Analysis → Spatial Analysis

## Note
GeoPulse uses simulated GPS data for educational and analytical purposes. It does not represent real individual movement.