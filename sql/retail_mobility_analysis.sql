
-- GeoPulse Retail Mobility Analysis

USE geopulse;

-- 1. Identify locations with the highest GPS activity

SELECT
    ROUND(Latitude, 3) AS latitude,
    ROUND(Longitude, 3) AS longitude,
    COUNT(*) AS total_visits,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    ROUND(Latitude, 3),
    ROUND(Longitude, 3)
ORDER BY total_visits DESC
LIMIT 20;


-- 2. Identify potential retail hotspots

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
HAVING COUNT(DISTINCT DeviceID) >= 5
ORDER BY unique_devices DESC, total_gps_records DESC
LIMIT 20;


-- 3. Analyse daily location traffic

SELECT
    DATE(`Timestamp`) AS activity_date,
    ROUND(Latitude, 2) AS latitude_area,
    ROUND(Longitude, 2) AS longitude_area,
    COUNT(*) AS total_records,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    DATE(`Timestamp`),
    ROUND(Latitude, 2),
    ROUND(Longitude, 2)
ORDER BY activity_date, total_records DESC;


-- 4. Identify peak retail movement hours

SELECT
    HOUR(`Timestamp`) AS activity_hour,
    COUNT(*) AS total_gps_records,
    COUNT(DISTINCT DeviceID) AS active_devices
FROM gps_data
GROUP BY HOUR(`Timestamp`)
ORDER BY total_gps_records DESC;


-- 5. Analyse weekday and weekend movement

SELECT
    CASE
        WHEN DAYOFWEEK(`Timestamp`) IN (1, 7)
        THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    COUNT(*) AS total_gps_records,
    COUNT(DISTINCT DeviceID) AS unique_devices
FROM gps_data
GROUP BY day_type;


-- 6. Identify devices visiting multiple geographical areas

SELECT
    DeviceID,
    COUNT(DISTINCT CONCAT(
        FLOOR(Latitude * 100) / 100,
        '_',
        FLOOR(Longitude * 100) / 100
    )) AS unique_areas_visited,
    COUNT(*) AS total_records
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY DeviceID
ORDER BY unique_areas_visited DESC;


-- 7. Calculate movement distance for each device

WITH ordered_locations AS (
    SELECT
        DeviceID,
        Latitude,
        Longitude,
        `Timestamp`,
        LAG(Latitude) OVER (
            PARTITION BY DeviceID
            ORDER BY `Timestamp`, GPSRecordID
        ) AS previous_latitude,
        LAG(Longitude) OVER (
            PARTITION BY DeviceID
            ORDER BY `Timestamp`, GPSRecordID
        ) AS previous_longitude
    FROM gps_data
    WHERE Latitude BETWEEN -90 AND 90
      AND Longitude BETWEEN -180 AND 180
),
distances AS (
    SELECT
        DeviceID,
        6371 * 2 * ASIN(
            SQRT(
                POWER(
                    SIN(RADIANS(
                        Latitude - previous_latitude
                    ) / 2), 2
                )
                +
                COS(RADIANS(previous_latitude))
                * COS(RADIANS(Latitude))
                * POWER(
                    SIN(RADIANS(
                        Longitude - previous_longitude
                    ) / 2), 2
                )
            )
        ) AS distance_km
    FROM ordered_locations
    WHERE previous_latitude IS NOT NULL
      AND previous_longitude IS NOT NULL
)
SELECT
    DeviceID,
    ROUND(SUM(distance_km), 3) AS estimated_total_distance_km
FROM distances
GROUP BY DeviceID
ORDER BY estimated_total_distance_km DESC;


-- 8. Generate retail location opportunity summary

SELECT
    FLOOR(Latitude * 100) / 100 AS latitude_cell,
    FLOOR(Longitude * 100) / 100 AS longitude_cell,
    COUNT(*) AS gps_activity,
    COUNT(DISTINCT DeviceID) AS potential_customer_devices,
    CASE
        WHEN COUNT(DISTINCT DeviceID) >= 20
            THEN 'High Potential'
        WHEN COUNT(DISTINCT DeviceID) >= 10
            THEN 'Medium Potential'
        ELSE 'Low Potential'
    END AS retail_opportunity
FROM gps_data
WHERE Latitude BETWEEN -90 AND 90
  AND Longitude BETWEEN -180 AND 180
GROUP BY
    FLOOR(Latitude * 100) / 100,
    FLOOR(Longitude * 100) / 100
ORDER BY potential_customer_devices DESC, gps_activity DESC;

