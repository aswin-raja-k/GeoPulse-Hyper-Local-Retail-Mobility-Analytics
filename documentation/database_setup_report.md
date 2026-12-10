# GeoPulse – SQL Analysis Methodology and Database Implementation

## 1. Overview

GeoPulse – Hyper-Local Retail Mobility Analytics is a database-driven project that uses GPS mobility records to examine geographical activity, device behaviour, and potential retail hotspots.

This document describes the SQL implementation approach, database operations, analytical methods, and data validation techniques used in the GeoPulse project.

**Database:** MySQL  
**Database Name:** `geopulse`  
**Primary Table:** `gps_data`  
**Dataset:** `GeoPulse_Madhapur_5000.csv`  
**Dataset Size:** 5,000 GPS records  
**Unique Devices:** 50  
**Working Branch:** `srivaishnavi-sql-analytics`

## 2. Database Structure

The project uses a relational database structure to organise GPS mobility records.

### Primary Table: gps_data

| Column | Data Type | Purpose |
|---|---|---|
| GPSRecordID | BIGINT | Unique record identifier |
| DeviceID | VARCHAR(100) | Identifies the GPS device |
| Latitude | DECIMAL(10,7) | Stores latitude coordinates |
| Longitude | DECIMAL(10,7) | Stores longitude coordinates |
| Timestamp | DATETIME | Stores GPS recording time |

The `GPSRecordID` column provides a unique identifier for each imported record.

The `DeviceID` column supports device-level grouping, while geographical coordinates and timestamps provide the information required for mobility analysis.

## 3. Data Import Workflow

The GPS dataset is stored in CSV format and imported into MySQL Workbench.

### Import Process

1. Prepare the GPS dataset.
2. Establish the GeoPulse database.
3. Create the `gps_data` table.
4. Import CSV records into the table.
5. Verify the imported data.
6. Execute validation queries.
7. Use validated records for analytical queries.

### Import Verification

The following SQL operations help verify the imported records:

```sql
SELECT COUNT(*) AS total_records
FROM gps_data;

SELECT COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data;

SELECT *
FROM gps_data
LIMIT 10;
```

These queries provide an initial overview of the imported dataset.

## 4. Data Quality Assessment

Data quality assessment is performed before using GPS records for analytical purposes.

### 4.1 Missing Value Identification

Checks for missing device identifiers, coordinates, and timestamps.

```sql
SELECT COUNT(*) AS missing_records
FROM gps_data
WHERE DeviceID IS NULL
   OR Latitude IS NULL
   OR Longitude IS NULL
   OR Timestamp IS NULL;
```

### 4.2 Coordinate Range Validation

Geographical coordinates are checked against valid latitude and longitude ranges.

```sql
SELECT *
FROM gps_data
WHERE Latitude NOT BETWEEN -90 AND 90
   OR Longitude NOT BETWEEN -180 AND 180;
```

### 4.3 Duplicate Record Identification

Examines repeated observations using device identifiers, coordinates, and timestamps.

```sql
SELECT
    DeviceID,
    Latitude,
    Longitude,
    Timestamp,
    COUNT(*) AS duplicate_count
FROM gps_data
GROUP BY
    DeviceID,
    Latitude,
    Longitude,
    Timestamp
HAVING COUNT(*) > 1;
```

### 4.4 Timestamp Validation

Examines GPS records containing future timestamps.

```sql
SELECT *
FROM gps_data
WHERE Timestamp > CURRENT_TIMESTAMP;
```

These validation queries help identify records that may require additional examination.

## 5. Device-Level Analytical Methodology

Device activity analysis examines the distribution of GPS records across individual devices.

### Total Records Per Device

```sql
SELECT
    DeviceID,
    COUNT(*) AS total_records
FROM gps_data
GROUP BY DeviceID
ORDER BY total_records DESC;
```

### Top 10 Active Devices

```sql
SELECT
    DeviceID,
    COUNT(*) AS total_records
FROM gps_data
GROUP BY DeviceID
ORDER BY total_records DESC
LIMIT 10;
```

### Device Activity Classification

```sql
SELECT
    DeviceID,
    COUNT(*) AS total_records,
    CASE
        WHEN COUNT(*) >= 100 THEN 'High Activity'
        WHEN COUNT(*) >= 50 THEN 'Medium Activity'
        ELSE 'Low Activity'
    END AS activity_level
FROM gps_data
GROUP BY DeviceID;
```

These queries demonstrate how SQL aggregation and conditional expressions can be used to classify device recording activity.

## 6. Temporal Analysis Methodology

Temporal analysis examines GPS activity across different time intervals.

### Daily Activity

```sql
SELECT
    DATE(Timestamp) AS activity_date,
    COUNT(*) AS total_records
FROM gps_data
GROUP BY DATE(Timestamp)
ORDER BY activity_date;
```

### Hourly Activity

```sql
SELECT
    HOUR(Timestamp) AS activity_hour,
    COUNT(*) AS total_records
FROM gps_data
GROUP BY HOUR(Timestamp)
ORDER BY activity_hour;
```

### Recording Gap Analysis

The `LAG()` window function can be used to compare consecutive GPS timestamps belonging to the same device.

```sql
WITH device_records AS (
    SELECT
        DeviceID,
        Timestamp,
        LAG(Timestamp) OVER (
            PARTITION BY DeviceID
            ORDER BY Timestamp
        ) AS previous_timestamp
    FROM gps_data
)
SELECT
    DeviceID,
    previous_timestamp,
    Timestamp,
    TIMESTAMPDIFF(
        MINUTE,
        previous_timestamp,
        Timestamp
    ) AS gap_minutes
FROM device_records
WHERE previous_timestamp IS NOT NULL
  AND TIMESTAMPDIFF(
        MINUTE,
        previous_timestamp,
        Timestamp
      ) > 30;
```

This method helps identify recording intervals that exceed 30 minutes.

## 7. Geographical Analysis Methodology

Geographical analysis uses latitude and longitude values to examine GPS record distribution.

### Coordinate Range Analysis

```sql
SELECT
    MIN(Latitude) AS minimum_latitude,
    MAX(Latitude) AS maximum_latitude,
    MIN(Longitude) AS minimum_longitude,
    MAX(Longitude) AS maximum_longitude
FROM gps_data;
```

### Grid-Based Location Grouping

Geographical coordinates can be grouped into approximate grid cells.

```sql
SELECT
    FLOOR(Latitude * 100) / 100 AS latitude_grid,
    FLOOR(Longitude * 100) / 100 AS longitude_grid,
    COUNT(*) AS gps_records,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
GROUP BY
    latitude_grid,
    longitude_grid
ORDER BY gps_records DESC;
```

Grid-based grouping helps identify geographical areas with relatively high GPS record concentrations.

## 8. GPS Movement and Anomaly Analysis

GPS movement analysis examines changes in geographical positions over time.

The analytical approach includes:

- Ordering GPS records by device and timestamp.
- Comparing consecutive geographical coordinates.
- Calculating approximate distance between locations.
- Estimating movement speed using elapsed time.
- Identifying unusually large location changes.

The Haversine formula can be used to estimate the distance between two geographical coordinates.

**Movement Speed = Distance / Elapsed Time**

Unusual values should be investigated rather than automatically treated as invalid GPS records.

## 9. Retail Mobility Insights

The project explores how GPS activity can provide information useful for hyper-local retail planning.

The analysis considers:

- Geographical concentration of GPS records.
- Number of distinct devices within geographical cells.
- Daily and hourly recording patterns.
- Device activity across different locations.
- Potential high-activity geographical areas.

These indicators can support preliminary retail hotspot exploration.

GPS record counts and device presence should not be interpreted directly as verified customer footfall or purchasing behaviour.

## 10. SQL Development Techniques

The following SQL techniques support the GeoPulse analytical workflow.

| Technique | Application |
|---|---|
| Filtering | Selecting relevant GPS records |
| Aggregation | Summarising GPS activity |
| Grouping | Analysing device and location categories |
| Conditional Logic | Classifying activity levels |
| Subqueries | Performing multi-stage analysis |
| CTEs | Structuring complex analytical queries |
| Window Functions | Comparing sequential observations |
| Date Functions | Extracting time-based information |
| Mathematical Functions | Supporting geographical calculations |

## 11. Project File Organisation

The database-related project files are organised into SQL scripts and technical documentation.

```text
GeoPulse-Hyper-Local-Retail-Mobility-Analytics/
│
├── documentation/
│   ├── database_setup_report.md
│   └── sql_analysis_methodology.md
│
├── sql/
│   ├── create_database.sql
│   ├── create_gps_table.sql
│   ├── validation_queries.sql
│   ├── gps_import_verification.sql
│   ├── device_activity_analysis.sql
│   ├── temporal_analysis.sql
│   ├── gps_spatial_coverage_analysis.sql
│   └── gps_anomaly_detection.sql
│
└── GeoPulse_Madhapur_5000.csv
```

This structure represents the intended organisation of the database scripts and documentation. Individual files should be included only when present in the repository.

## 12. Development Contributions

The database development work progressed through four weekly stages.

### Week 1 – Database Foundation
- MySQL database creation.
- GPS table design.
- Data type selection.
- Database verification.
- Initial technical documentation.

### Week 2 – Data Validation
- GPS data import verification.
- SQL validation queries.
- Device-level analysis development.
- Initial temporal analysis.

### Week 3 – Analytical Query Development
- Device activity analysis.
- Daily and hourly GPS activity analysis.
- Time-gap identification.
- SQL query refinement.
- Documentation updates.

### Week 4 – Geographical and Mobility Analysis
- Geographical coordinate analysis.
- Grid-based location grouping.
- Potential hotspot exploration.
- Retail mobility analysis.
- Technical documentation improvements.

## 13. Technical Challenges and Considerations

Some important considerations during database development include:

- Maintaining consistency between CSV columns and database table definitions.
- Handling missing and repeated GPS observations.
- Validating geographical coordinate ranges.
- Ordering records correctly for sequential movement analysis.
- Calculating time differences between GPS observations.
- Interpreting location density without assuming actual customer traffic.
- Keeping SQL scripts organised and reusable.

## 14. Future Enhancements

Potential improvements to the project include:

- Interactive GPS location maps.
- Power BI dashboards for mobility insights.
- Advanced geographical clustering.
- Automated data validation workflows.
- Improved movement visualisation.
- More detailed retail hotspot analysis.
- Integration of additional GPS datasets.

## 15. Conclusion

GeoPulse demonstrates the use of relational database development and SQL analytical techniques for GPS mobility analysis.

The database implementation covers structured data storage, CSV import verification, data quality assessment, device activity analysis, temporal analysis, geographical grouping, and movement pattern exploration.

The project provides practical experience in MySQL, SQL query development, analytical problem-solving, technical documentation, and GitHub version control.

The overall objective is to transform GPS mobility records into meaningful geographical and time-based information that can support hyper-local retail analytics.