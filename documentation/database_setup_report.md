
# GeoPulse – Hyper-Local Retail Mobility Analytics

GeoPulse is a data analytics project designed to explore GPS-based mobility patterns and geographical activity for hyper-local retail insights. It combines SQL-based data processing, mobility analysis, and interactive visualizations to understand where and when device activity is recorded.

The project focuses on transforming raw GPS observations into structured information that can help explore geographical hotspots, device activity, temporal trends, and potential retail opportunities.

---

## Project Overview

| Attribute | Details |
|---|---|
| Project Name | GeoPulse – Hyper-Local Retail Mobility Analytics |
| Domain | Data Analytics / Geospatial Analytics |
| Database | MySQL |
| Database Name | `geopulse` |
| Main Table | `gps_data` |
| Dataset | `GeoPulse_Madhapur_5000.csv` |
| Dataset Size | 5,000 GPS records |
| Unique Devices | 50 |
| Primary Tools | MySQL, MySQL Workbench, SQL, Git, GitHub |

## Project Objectives

- Organise GPS mobility data in a structured MySQL database.
- Validate GPS records and identify potential data-quality issues.
- Analyse device-level activity and recording patterns.
- Explore daily and hourly mobility trends.
- Examine geographical distribution and potential high-density areas.
- Identify unusual GPS movements for further investigation.
- Present analytical outputs through interactive visualizations.
- Explore how mobility patterns can support hyper-local retail planning.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| MySQL | Database creation, storage, and querying |
| MySQL Workbench | Database management and SQL execution |
| SQL | Data validation and mobility analysis |
| Git | Version control |
| GitHub | Source code and project collaboration |
| Dashboard / Visualizations | Presenting analytical insights |

---

## Dataset Description

The project uses a GPS mobility dataset named:

`GeoPulse_Madhapur_5000.csv`

The dataset contains 5,000 GPS records representing activity from 50 unique devices.

### Dataset Attributes

| Column | Description |
|---|---|
| GPSRecordID | Unique identifier for each GPS record |
| DeviceID | Identifier associated with a device |
| Latitude | Geographic latitude coordinate |
| Longitude | Geographic longitude coordinate |
| Timestamp | Date and time of the GPS observation |

### Dataset Purpose

The GPS records are used to study:

- Device activity and frequency.
- Location distribution.
- Time-based recording patterns.
- Geographical density.
- Movement between recorded coordinates.

---

## Database Design

The project uses a MySQL database named `geopulse`.

### Database Creation

```sql
CREATE DATABASE IF NOT EXISTS geopulse;
USE geopulse;
```

### Main Table: `gps_data`

| Column | Data Type | Description |
|---|---|---|
| GPSRecordID | BIGINT AUTO_INCREMENT | Primary key |
| DeviceID | VARCHAR(100) | Device identifier |
| Latitude | DECIMAL(10,7) | Latitude coordinate |
| Longitude | DECIMAL(10,7) | Longitude coordinate |
| Timestamp | DATETIME | GPS observation timestamp |

The table structure can be verified using:

```sql
DESCRIBE gps_data;
```

---

## Data Processing and Analysis

The SQL workflow is organised into multiple analytical stages.

### 1. Data Import and Verification

- Importing the GPS CSV dataset into MySQL.
- Checking total imported records.
- Verifying distinct device identifiers.
- Reviewing sample records and table structure.

### 2. Data Validation

SQL validation checks cover:

- Missing and NULL values.
- Latitude and longitude range checks.
- Zero-coordinate records.
- Duplicate observations.
- Future timestamps.
- Earliest and latest recorded timestamps.

These checks help assess the reliability and consistency of the dataset.

### 3. Device Activity Analysis

Device-level analysis helps understand how frequently GPS observations are recorded.

Key analysis areas:

- Total records per device.
- Top devices based on record count.
- Average, minimum, and maximum device activity.
- First and last recorded timestamps.
- Activity classification using conditional SQL expressions.

### 4. Temporal Analysis

Temporal analysis explores when GPS observations occur.

Key analysis areas:

- Daily GPS record counts.
- Active devices per day.
- Hourly activity distribution.
- Time gaps between consecutive observations.
- Recording gaps greater than 30 minutes.

SQL functions such as `DATE()`, `HOUR()`, `TIMESTAMPDIFF()`, and window functions support these analyses.

### 5. Spatial Coverage Analysis

Spatial analysis uses latitude and longitude coordinates to understand geographical distribution.

Key analysis areas:

- Geographic coordinate ranges.
- Grid-based location grouping.
- GPS record density by grid cell.
- Device distribution across geographical cells.
- Potential high-density locations.

### 6. GPS Movement and Anomaly Analysis

Movement analysis compares consecutive GPS observations to explore possible movement patterns.

Key analysis areas:

- Distance between consecutive GPS coordinates.
- Unusually large location jumps.
- Estimated movement speed.
- Potentially anomalous GPS observations.

The Haversine formula can be used to estimate geographical distance between coordinates.

### 7. Retail Mobility Insights

The combined analysis of device, time, and location information helps explore:

- Potential geographical hotspots.
- Areas with higher recorded GPS activity.
- Daily and hourly activity patterns.
- Weekday and weekend activity differences.
- Device movement across geographical areas.
- Potential locations for further retail investigation.

---

## Dashboard and Visualization

The dashboard provides a visual presentation of the project's analytical outputs.

It helps communicate mobility-related information through visual summaries and interactive representations.

The visualization layer supports exploration of:

- GPS activity distribution.
- Device-level activity.
- Temporal patterns.
- Geographical coverage.
- Potential mobility hotspots.

The dashboard complements the SQL analysis by making the resulting information easier to interpret.

---

## SQL Concepts Applied

The project uses several MySQL concepts and functions:

- Database and table creation.
- Primary keys and AUTO_INCREMENT.
- SELECT, WHERE, ORDER BY.
- GROUP BY and HAVING.
- Aggregate functions: COUNT(), MIN(), MAX(), AVG().
- CASE statements.
- Subqueries and Common Table Expressions.
- Window functions such as LAG().
- Date and time functions.
- Mathematical and trigonometric functions.
- Haversine distance calculation.

---

## Project Workflow

```text
GPS Dataset (CSV)
       |
       v
MySQL Database Setup
       |
       v
GPS Table Creation
       |
       v
Data Import
       |
       v
Data Validation
       |
       v
SQL Analysis
       |
       +----------------------+
       |          |           |
       v          v           v
   Device      Temporal     Spatial
   Analysis    Analysis     Analysis
       |          |           |
       +----------+-----------+
                  |
                  v
          Mobility Insights
                  |
                  v
       Dashboard / Visualizations
```

---

## Repository Structure

The repository contains database scripts and project documentation.

```text
GeoPulse-Hyper-Local-Retail-Mobility-Analytics/
│
├── documentation/
│   ├── database_setup_report.md
│   └── sql_analysis_methodology.md
│
├── create_database.sql
├── create_gps_table.sql
├── validation_queries.sql
├── gps_import_verification.sql
├── device_activity_analysis.sql
├── temporal_analysis.sql
├── retail_mobility_analysis.sql
│
├── GeoPulse_Madhapur_5000.csv
└── README.md
```

Additional spatial-analysis and anomaly-detection scripts may be included depending on the current repository version.

---

## How to Run the Database Component

### Step 1: Clone the Repository

```bash
git clone https://github.com/aswin-raja-k/GeoPulse-Hyper-Local-Retail-Mobility-Analytics.git
```

### Step 2: Open MySQL Workbench

Connect to your MySQL server.

### Step 3: Create the Database

Execute:

```sql
CREATE DATABASE IF NOT EXISTS geopulse;
USE geopulse;
```

### Step 4: Create the GPS Table

Execute the `create_gps_table.sql` script.

### Step 5: Import the Dataset

Import `GeoPulse_Madhapur_5000.csv` into the `gps_data` table using MySQL Workbench.

Ensure that the CSV columns are mapped correctly to the table structure.

### Step 6: Verify the Imported Data

```sql
SELECT COUNT(*) AS total_records
FROM gps_data;

SELECT COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data;

SELECT *
FROM gps_data
LIMIT 10;
```

### Step 7: Execute the Analysis Scripts

Run the relevant SQL scripts to perform data validation, device activity analysis, temporal analysis, geographical analysis, and retail mobility analysis.

---

## My Contributions

My primary contribution to GeoPulse focused on database development and SQL-based analytics.

- Created and configured the MySQL database.
- Designed the GPS data table and its column structure.
- Worked on GPS dataset importing and verification.
- Developed SQL queries for data validation and quality checks.
- Performed device-level activity analysis.
- Developed temporal analysis queries to study GPS recording patterns.
- Contributed to geographical distribution and mobility analysis.
- Maintained SQL scripts and technical documentation.
- Used Git and GitHub for version control and project updates.

Through this work, I gained practical experience in database management, SQL querying, data validation, analytical thinking, and collaborative project development.

---

## Analytical Considerations

GPS records represent recorded device observations, not confirmed customer visits or actual foot traffic.

Therefore:

- High GPS record density should be interpreted as recorded device activity.
- Unusual movement patterns should be investigated rather than automatically treated as errors.
- GPS sampling frequency and data quality can affect analytical results.
- Retail opportunities identified through this analysis require additional business validation.

---

## Future Enhancements

- Improve geographical visualization and hotspot exploration.
- Add more advanced spatial analysis.
- Introduce additional data-quality checks.
- Improve movement analysis and anomaly detection.
- Extend the dashboard with more interactive filters.
- Integrate additional datasets for richer retail mobility insights.

---

## Conclusion

GeoPulse demonstrates how GPS mobility data can be organised, validated, and analysed using MySQL and SQL.

By combining database development, device activity analysis, temporal analysis, geographical exploration, and dashboard visualizations, the project provides a foundation for understanding recorded mobility patterns and exploring potential hyper-local retail insights.

