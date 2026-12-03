# GeoPulse – Hyper-Local Retail Mobility Analytics

Hyper-local retail mobility analytics using GPS data, SQL-based analysis, and interactive visualizations.

# GeoPulse – MySQL Database Setup, Validation and Mobility Analysis

## About the Project

GeoPulse is a GPS mobility analytics project focused on storing, managing, validating, and analysing simulated GPS location records using MySQL.

The database development phase includes GPS table design, data quality validation, device activity analysis, temporal analysis, and geographical mobility analysis.

## Technologies Used

- MySQL Community Server
- MySQL Workbench
- SQL
- Git and GitHub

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
├── .gitignore
└── README.md
```

## Database Details

- **Database:** `geopulse`
- **Main Table:** `gps_data`
- **Primary Key:** `GPSRecordID`
- **GPS Columns:** `DeviceID`, `Latitude`, `Longitude`, `Timestamp`
- **DBMS:** MySQL Community Server

## Setup Instructions

1. Install MySQL Community Server and MySQL Workbench.
2. Open MySQL Workbench and connect to the MySQL server.
3. Execute `sql/create_database.sql` to create the database.
4. Execute `sql/create_gps_table.sql` to create the GPS table.
5. Import the cleaned GPS dataset into the `gps_data` table when it becomes available.
6. Execute the SQL validation and analysis scripts to examine the GPS records.

## SQL Analysis Modules

### 1. Database Creation

Creates the `geopulse` database and provides the environment for GPS data storage.

### 2. GPS Table Design

Defines the GPS table structure with a unique record identifier, device ID, latitude, longitude, and timestamp.

### 3. Data Validation

The `validation_queries.sql` and `gps_import_verification.sql` scripts contain checks for:

- Total GPS records
- Missing values
- Invalid geographical coordinates
- Duplicate GPS records
- Unique devices
- Zero coordinates
- Future timestamps
- Geographical coverage
- Import record verification

### 4. Device Activity Analysis

The `device_activity_analysis.sql` script focuses on:

- Device-wise GPS record counts
- Highly active devices
- Device activity summaries
- First and last recorded activity
- Device activity classification

### 5. Temporal GPS Analysis

The `temporal_analysis.sql` script examines:

- Daily GPS recording frequency
- Active devices per day
- Hourly GPS activity
- Daily activity summaries
- Time intervals between consecutive GPS records
- Recording gaps exceeding 30 minutes

## Dataset

The project uses simulated GPS mobility data.

The cleaned GPS dataset is expected to be placed in the `data/` directory. Dataset import verification and actual data-based analysis depend on the availability of the cleaned CSV file.

## Documentation

Refer to `documentation/database_setup_report.md` for detailed information about:

- Database creation and table design
- Data validation procedures
- GPS mobility analysis
- Temporal activity analysis
- Development progress and project details

## GitHub Branch

- **Assigned Branch:** `srivaishnavi-sql-analytics`
- **Repository:** GeoPulse – Hyper-Local Retail Mobility Analytics

All database scripts, documentation, and development updates are maintained in the assigned branch. Changes are committed and pushed to GitHub regularly without making direct commits to the `main` branch.