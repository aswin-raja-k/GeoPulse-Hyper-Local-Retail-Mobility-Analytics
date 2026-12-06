# GeoPulse – Hyper-Local Retail Mobility Analytics

## Project Overview
GeoPulse is a GPS-based mobility analytics project focused on understanding device movement, location patterns, and temporal activity using MySQL. The project prepares and analyses GPS records to support hyper-local retail insights.

## Technology Stack
- MySQL
- MySQL Workbench
- SQL
- Git and GitHub

## Database Details
- **Database:** `geopulse`
- **Table:** `gps_data`

| Column | Description |
|---|---|
| GPSRecordID | Unique GPS record identifier |
| DeviceID | Device identifier |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |
| Timestamp | Date and time of GPS record |

## Project Structure
```text
GeoPulse/
├── data/
├── documentation/
│   └── database_setup_report.md
├── sql/
│   ├── create_database.sql
│   ├── create_gps_table.sql
│   ├── validation_queries.sql
│   ├── gps_import_verification.sql
│   ├── device_activity_analysis.sql
│   └── temporal_analysis.sql
└── README.md
```

## SQL Analysis Modules

### 1. Database Setup
Creates the GeoPulse database and GPS table.

### 2. Data Validation
Includes queries for record counts, missing values, coordinate ranges, duplicate records, and unique devices.

### 3. GPS Import Verification
Provides checks to compare imported records with the expected dataset.

### 4. Device Activity Analysis
Prepares device-wise summaries, GPS record counts, and first and last recorded activity.

### 5. Temporal Analysis
Examines GPS activity by date and hour, recording intervals, and possible gaps in device activity.

## Dataset Status
The cleaned GPS dataset is expected from the data preparation team. CSV import and dataset-dependent analysis will be completed after the file is received and verified. No import results are claimed at this stage.

## Current Progress
- MySQL database and GPS table scripts prepared.
- Data validation queries prepared.
- GPS import verification queries prepared.
- Device activity analysis scripts prepared.
- Temporal analysis scripts prepared.
- Project documentation maintained.
- Dataset import and result validation are pending CSV availability.

## Documentation
Refer to `documentation/database_setup_report.md` for database setup details, validation methodology, and project progress.

## GitHub
**Branch:** `srivaishnavi-sql-analytics`

Project updates are maintained in the working branch.
## 13. GPS Data Quality and Analysis Readiness

### Data Quality Checks

Before performing mobility analysis, GPS records should be checked for the following conditions:

1. **Record completeness:** Verify that each record contains a valid device identifier, latitude, longitude, and timestamp.
2. **Coordinate validity:** Ensure latitude values fall between -90 and 90 and longitude values fall between -180 and 180.
3. **Duplicate records:** Identify repeated GPS entries to avoid counting the same observation more than once.
4. **Timestamp consistency:** Check for missing, invalid, or future timestamps.
5. **Device activity:** Examine the number of GPS records available for each device.
6. **Recording gaps:** Identify unusually long intervals between consecutive GPS observations.

### Mobility Analysis Preparation

The validated GPS records can support the following analysis:

- Device-wise GPS activity summaries.
- Daily and hourly activity distributions.
- First and last recorded timestamps for each device.
- Time gaps between consecutive GPS observations.
- Geographic coverage based on recorded coordinates.
- Preliminary movement analysis using consecutive GPS locations.

### Analysis Limitations

- GPS coordinates may contain measurement errors or noise.
- Large gaps between observations can affect movement estimates.
- Straight-line distance calculations do not represent actual road distance.
- Analysis thresholds should be reviewed after examining the cleaned dataset.

### Current Status

The database setup and SQL analysis scripts have been prepared. The cleaned GPS CSV dataset is still awaited. Therefore, final import verification and dataset-dependent analysis results remain pending.

This report will be updated after the dataset is received and the analysis queries are executed.