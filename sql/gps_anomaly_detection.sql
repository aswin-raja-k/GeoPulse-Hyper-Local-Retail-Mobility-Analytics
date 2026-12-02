
USE geopulse;

-- 1. Identify unusually large location jumps between GPS records

WITH ordered_locations AS (
    SELECT
        DeviceID,
        GPSRecordID,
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
        ) AS previous_longitude,
        LAG(`Timestamp`) OVER (
            PARTITION BY DeviceID
            ORDER BY `Timestamp`, GPSRecordID
        ) AS previous_timestamp
    FROM gps_data
    WHERE Latitude BETWEEN -90 AND 90
      AND Longitude BETWEEN -180 AND 180
),
movement_data AS (
    SELECT
        *,
        6371 * 2 * ASIN(
            SQRT(
                POWER(SIN(RADIANS(
                    Latitude - previous_latitude
                ) / 2), 2)
                +
                COS(RADIANS(previous_latitude))
                * COS(RADIANS(Latitude))
                * POWER(SIN(RADIANS(
                    Longitude - previous_longitude
                ) / 2), 2)
            )
        ) AS distance_km,
        TIMESTAMPDIFF(
            SECOND,
            previous_timestamp,
            `Timestamp`
        ) AS time_difference_seconds
    FROM ordered_locations
    WHERE previous_timestamp IS NOT NULL
)
SELECT
    DeviceID,
    GPSRecordID,
    previous_timestamp,
    `Timestamp`,
    ROUND(distance_km, 3) AS distance_km,
    time_difference_seconds
FROM movement_data
WHERE distance_km > 5
ORDER BY distance_km DESC;


-- 2. Detect unusually high estimated GPS speeds

WITH ordered_locations AS (
    SELECT
        DeviceID,
        GPSRecordID,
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
        ) AS previous_longitude,
        LAG(`Timestamp`) OVER (
            PARTITION BY DeviceID
            ORDER BY `Timestamp`, GPSRecordID
        ) AS previous_timestamp
    FROM gps_data
    WHERE Latitude BETWEEN -90 AND 90
      AND Longitude BETWEEN -180 AND 180
),
speed_analysis AS (
    SELECT
        DeviceID,
        GPSRecordID,
        `Timestamp`,
        6371 * 2 * ASIN(
            SQRT(
                POWER(SIN(RADIANS(
                    Latitude - previous_latitude
                ) / 2), 2)
                +
                COS(RADIANS(previous_latitude))
                * COS(RADIANS(Latitude))
                * POWER(SIN(RADIANS(
                    Longitude - previous_longitude
                ) / 2), 2)
            )
        ) AS distance_km,
        TIMESTAMPDIFF(
            SECOND,
            previous_timestamp,
            `Timestamp`
        ) AS time_difference_seconds
    FROM ordered_locations
    WHERE previous_timestamp IS NOT NULL
)
SELECT
    DeviceID,
    GPSRecordID,
    `Timestamp`,
    ROUND(distance_km, 3) AS distance_km,
    time_difference_seconds,
    ROUND(
        distance_km * 3600 / time_difference_seconds,
        2
    ) AS estimated_speed_kmh
FROM speed_analysis
WHERE time_difference_seconds > 0
  AND distance_km * 3600 / time_difference_seconds > 120
ORDER BY estimated_speed_kmh DESC;


-- 3. Count suspicious movement records per device

WITH ordered_locations AS (
    SELECT
        DeviceID,
        GPSRecordID,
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
        ) AS previous_longitude,
        LAG(`Timestamp`) OVER (
            PARTITION BY DeviceID
            ORDER BY `Timestamp`, GPSRecordID
        ) AS previous_timestamp
    FROM gps_data
    WHERE Latitude BETWEEN -90 AND 90
      AND Longitude BETWEEN -180 AND 180
),
movement_data AS (
    SELECT
        DeviceID,
        TIMESTAMPDIFF(
            SECOND,
            previous_timestamp,
            `Timestamp`
        ) AS time_difference_seconds,
        6371 * 2 * ASIN(
            SQRT(
                POWER(SIN(RADIANS(
                    Latitude - previous_latitude
                ) / 2), 2)
                +
                COS(RADIANS(previous_latitude))
                * COS(RADIANS(Latitude))
                * POWER(SIN(RADIANS(
                    Longitude - previous_longitude
                ) / 2), 2)
            )
        ) AS distance_km
    FROM ordered_locations
    WHERE previous_timestamp IS NOT NULL
)
SELECT
    DeviceID,
    COUNT(*) AS suspicious_records
FROM movement_data
WHERE distance_km > 5
   OR (
       time_difference_seconds > 0
       AND distance_km * 3600 / time_difference_seconds > 120
   )
GROUP BY DeviceID
ORDER BY suspicious_records DESC;
