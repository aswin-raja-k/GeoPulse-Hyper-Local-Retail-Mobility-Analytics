# GeoPulse – Database Setup and SQL Analysis Report

## 1. Project Overview

**Project Name:** GeoPulse – Hyper-Local Retail Mobility Analytics

**Database:** MySQL

**Database Name:** `geopulse`

**Primary Table:** `gps_data`

**Tools Used:** MySQL Workbench, MySQL

GeoPulse is a data analytics project that uses GPS mobility data to examine device movement patterns, geographical activity, and potential retail hotspots.

## 2. Database Creation

Created the GeoPulse database using MySQL Workbench.

```sql
CREATE DATABASE IF NOT EXISTS geopulse;
USE geopulse;
```

Verified database creation using `SHOW DATABASES` and `SELECT DATABASE()`.

## 3. Table Creation

Created the `gps_data` table to store GPS mobility records.

| Column | Data Type | Description |
|---|---|---|
| GPSRecordID | BIGINT | Auto-increment primary key |
| DeviceID | VARCHAR(100) | Unique device identifier |
| Latitude | DECIMAL(10,7) | GPS latitude |
| Longitude | DECIMAL(10,7) | GPS longitude |
| Timestamp | DATETIME | GPS recording date and time |

The table structure was verified using:

```sql
DESCRIBE gps_data;
```

## 4. CSV Data Import

Imported the GPS dataset into the `gps_data` table using MySQL Workbench.

The imported dataset contains:

| Metric | Value |
|---|---:|
| Total GPS Records | 5,000 |
| Unique Devices | 50 |
| Number of Columns | 5 |

Sample GPS records were retrieved successfully using SQL SELECT queries.

## 5. Data Validation and Import Verification

Developed SQL queries to examine the imported GPS dataset.

The validation queries cover:

- Total GPS record count
- Unique device identification
- Missing values
- Invalid latitude and longitude values
- Zero coordinates
- Future timestamps
- Duplicate GPS observations
- Geographical coordinate ranges
- First and last recording timestamps

## 6. Device Activity Analysis

Developed SQL queries to analyse GPS activity across individual devices.

The analysis includes:

- GPS records per device
- Top 10 most active devices
- Devices with more than 100 GPS records
- Average, maximum and minimum device activity
- First and last recorded activity
- Device activity classification

SQL aggregation functions, GROUP BY, HAVING, ORDER BY and CASE statements were used.

## 7. Temporal Analysis

Developed SQL queries to examine GPS activity over time.

The analysis includes:

- Daily GPS record counts
- Active devices per day
- Hourly GPS activity
- Daily device activity summaries
- Time differences between consecutive GPS records
- Identification of recording gaps greater than 30 minutes

SQL date functions, TIMESTAMPDIFF and LAG window functions were used.

## 8. Spatial Coverage Analysis

Developed SQL queries to examine the geographical distribution of GPS records.

The analysis includes:

- Overall geographical coverage
- Latitude and longitude ranges
- Geographical grid-cell division
- Top 10 GPS-dense geographical areas
- Device-wise geographical coverage
- Number of devices in each geographical cell
- Daily GPS density by geographical area
- Location density percentage
- Geographical hotspot identification
- Device-level GPS record density

Geographical grid cells were created using latitude and longitude coordinates.

## 9. GPS Anomaly Detection

Developed SQL queries to identify unusual GPS movement patterns.

The analysis includes:

- Detection of unusually large location jumps
- Estimation of geographical distance between consecutive GPS points
- Detection of unusually high estimated GPS speeds
- Identification of suspicious movement records per device

The Haversine formula was implemented using SQL mathematical and trigonometric functions to estimate distances between GPS coordinates.

## 10. Retail Mobility Analysis

Developed SQL queries to derive mobility-related insights for retail analytics.

The analysis includes:

- Identification of locations with high GPS activity
- Potential retail hotspot identification
- Daily geographical traffic analysis
- Peak GPS activity hours
- Weekday and weekend activity comparison
- Identification of devices visiting multiple geographical areas
- Estimated distance travelled by individual devices
- Retail opportunity classification based on geographical device activity

The analysis uses GPS record density, distinct device counts, geographical grid cells and movement calculations.

## 11. SQL Concepts and Functions Used

The project uses the following MySQL concepts:

- Database and table creation
- Primary keys and AUTO_INCREMENT
- Data types
- SELECT, WHERE and ORDER BY
- GROUP BY and HAVING
- Aggregate functions
- Subqueries
- Common Table Expressions (CTEs)
- CASE statements
- Window functions
- LAG()
- Date and time functions
- Mathematical and trigonometric functions
- Haversine distance calculation

## 12. Project SQL Files

The following SQL scripts were developed for GeoPulse:

| SQL File | Purpose |
|---|---|
| `create_database.sql` | Database creation |
| `create_gps_table.sql` | GPS table creation |
| `validation_queries.sql` | GPS data validation |
| `gps_import_verification.sql` | CSV import verification |
| `device_activity_analysis.sql` | Device activity analysis |
| `temporal_analysis.sql` | Time-based analysis |
| `gps_spatial_coverage_analysis.sql` | Geographical coverage analysis |
| `gps_anomaly_detection.sql` | GPS anomaly detection |
| `retail_mobility_analysis.sql` | Retail mobility analysis |

## 13. Conclusion

The GeoPulse project database was created using MySQL Workbench, and the GPS dataset was imported into the `gps_data` table.

SQL scripts were developed for data validation, device activity analysis, temporal analysis, spatial coverage analysis, GPS anomaly detection and retail mobility analysis.

The project demonstrates the use of MySQL for managing GPS mobility data and deriving geographical and time-based analytical insights for hyper-local retail applications.