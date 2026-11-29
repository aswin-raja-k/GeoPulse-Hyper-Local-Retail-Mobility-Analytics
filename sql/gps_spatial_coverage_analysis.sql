
USE geopulse;

-- 1. Overall geographical coverage
SELECT
    COUNT(*) AS total_gps_records,
    COUNT(DISTINCT DeviceID) AS total_devices,
    MIN(Latitude) AS minimum_latitude,
    MAX(Latitude) AS maximum_latitude,
    MIN(Longitude) AS minimum_longitude,
    MAX(Longitude) AS maximum_longitude
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180;

-- 2. Divide geographical locations into grid cells
-- Each cell represents approximately 0.01 degrees.
SELECT
    FLOOR(Latitude * 100) / 100 AS latitude_cell,
    FLOOR(Longitude * 100) / 100 AS longitude_cell,
    COUNT(*) AS gps_record_count,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    FLOOR(Latitude * 100) / 100,
    FLOOR(Longitude * 100) / 100
ORDER BY gps_record_count DESC;

-- 3. Identify the top 10 GPS-dense geographical areas
SELECT
    FLOOR(Latitude * 100) / 100 AS latitude_cell,
    FLOOR(Longitude * 100) / 100 AS longitude_cell,
    COUNT(*) AS gps_record_count,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    FLOOR(Latitude * 100) / 100,
    FLOOR(Longitude * 100) / 100
ORDER BY gps_record_count DESC
LIMIT 10;

-- 4. Analyse geographical coverage by individual device
SELECT
    DeviceID,
    COUNT(*) AS total_records,
    MIN(Latitude) AS minimum_latitude,
    MAX(Latitude) AS maximum_latitude,
    MIN(Longitude) AS minimum_longitude,
    MAX(Longitude) AS maximum_longitude
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY DeviceID
ORDER BY total_records DESC;

-- 5. Count devices recorded in each geographical grid cell
SELECT
    FLOOR(Latitude * 100) / 100 AS latitude_cell,
    FLOOR(Longitude * 100) / 100 AS longitude_cell,
    COUNT(DISTINCT DeviceID) AS devices_in_area
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    FLOOR(Latitude * 100) / 100,
    FLOOR(Longitude * 100) / 100
ORDER BY devices_in_area DESC;

-- 6. Daily GPS density by geographical area
SELECT
    DATE(`Timestamp`) AS activity_date,
    FLOOR(Latitude * 100) / 100 AS latitude_cell,
    FLOOR(Longitude * 100) / 100 AS longitude_cell,
    COUNT(*) AS gps_record_count,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
  AND `Timestamp` IS NOT NULL
GROUP BY
    DATE(`Timestamp`),
    FLOOR(Latitude * 100) / 100,
    FLOOR(Longitude * 100) / 100
ORDER BY activity_date, gps_record_count DESC;

USE geopulse;

-- 7. GPS location density percentage and hotspot classification

WITH grid_density AS (
    SELECT
        FLOOR(Latitude * 100) / 100 AS latitude_cell,
        FLOOR(Longitude * 100) / 100 AS longitude_cell,
        COUNT(*) AS gps_record_count,
        COUNT(DISTINCT DeviceID) AS unique_devices
    FROM gps_data
    WHERE Latitude BETWEEN -90 AND 90
      AND Longitude BETWEEN -180 AND 180
    GROUP BY
        FLOOR(Latitude * 100) / 100,
        FLOOR(Longitude * 100) / 100
),
density_percentage AS (
    SELECT
        latitude_cell,
        longitude_cell,
        gps_record_count,
        unique_devices,
        ROUND(
            gps_record_count * 100.0 /
            SUM(gps_record_count) OVER (),
            2
        ) AS record_percentage
    FROM grid_density
)
SELECT
    latitude_cell,
    longitude_cell,
    gps_record_count,
    unique_devices,
    record_percentage,
    CASE
        WHEN record_percentage >= 10 THEN 'High Density'
        WHEN record_percentage >= 3 THEN 'Medium Density'
        ELSE 'Low Density'
    END AS density_category
FROM density_percentage
ORDER BY record_percentage DESC;


-- 8. Identify geographical hotspots with multiple devices

SELECT
    FLOOR(Latitude * 100) / 100 AS latitude_cell,
    FLOOR(Longitude * 100) / 100 AS longitude_cell,
    COUNT(*) AS total_gps_records,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    FLOOR(Latitude * 100) / 100,
    FLOOR(Longitude * 100) / 100
HAVING COUNT(DISTINCT DeviceID) >= 2
ORDER BY total_gps_records DESC;


-- 9. Calculate GPS record density by device and geographical cell

SELECT
    DeviceID,
    FLOOR(Latitude * 100) / 100 AS latitude_cell,
    FLOOR(Longitude * 100) / 100 AS longitude_cell,
    COUNT(*) AS records_in_cell
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    DeviceID,
    FLOOR(Latitude * 100) / 100,
    FLOOR(Longitude * 100) / 100
ORDER BY DeviceID, records_in_cell DESC;
