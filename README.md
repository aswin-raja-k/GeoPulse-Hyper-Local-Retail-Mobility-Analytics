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