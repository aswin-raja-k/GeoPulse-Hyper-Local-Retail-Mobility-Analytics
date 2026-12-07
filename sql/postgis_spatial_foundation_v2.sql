
/*
============================================================
GeoPulse - PostGIS Spatial Foundation v2
PostgreSQL 18 | PostGIS 3.6
Dataset: Madhapur synthetic GPS mobility data
Expected: 5,000 records | 250 devices | 20 records/device
SRID: 4326 | X = Longitude | Y = Latitude
============================================================
*/

-- 1. Enable PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;

SELECT PostGIS_Full_Version();


-- 2. Create GPS spatial table
CREATE TABLE IF NOT EXISTS gps_points (
    record_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    device_id VARCHAR(100) NOT NULL,
    latitude DOUBLE PRECISION NOT NULL,
    longitude DOUBLE PRECISION NOT NULL,
    recorded_at TIMESTAMP NOT NULL,
    geom GEOMETRY(Point, 4326),

    CONSTRAINT valid_latitude
        CHECK (latitude BETWEEN -90 AND 90),

    CONSTRAINT valid_longitude
        CHECK (longitude BETWEEN -180 AND 180)
);


-- 3. Convert GPS coordinates into spatial geometry
UPDATE gps_points
SET geom = ST_SetSRID(
    ST_MakePoint(longitude, latitude),
    4326
)
WHERE geom IS NULL;


-- 4. Create indexes
CREATE INDEX IF NOT EXISTS idx_gps_points_geom
ON gps_points USING GIST (geom);

CREATE INDEX IF NOT EXISTS idx_gps_points_device
ON gps_points (device_id);

CREATE INDEX IF NOT EXISTS idx_gps_points_timestamp
ON gps_points (recorded_at);


-- 5. Dataset overview
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT device_id) AS unique_devices,
    MIN(recorded_at) AS first_timestamp,
    MAX(recorded_at) AS last_timestamp
FROM gps_points;


-- 6. Verify expected device distribution
SELECT
    COUNT(DISTINCT device_id) AS actual_devices,
    CASE
        WHEN COUNT(DISTINCT device_id) = 250
        THEN 'PASS'
        ELSE 'CHECK REQUIRED'
    END AS validation_status
FROM gps_points;

SELECT
    device_id,
    COUNT(*) AS record_count,
    CASE
        WHEN COUNT(*) = 20 THEN 'EXPECTED'
        ELSE 'CHECK REQUIRED'
    END AS validation_status
FROM gps_points
GROUP BY device_id
ORDER BY device_id;


-- 7. Check unexpected record counts
SELECT device_id, COUNT(*) AS record_count
FROM gps_points
GROUP BY device_id
HAVING COUNT(*) <> 20;


-- 8. Verify spatial geometry
SELECT
    record_id,
    device_id,
    ST_AsText(geom) AS spatial_point,
    ST_SRID(geom) AS srid
FROM gps_points
WHERE geom IS NOT NULL
LIMIT 10;


-- 9. Madhapur study-area boundary check
-- Bounds from the project's synthetic dataset specification
SELECT
    COUNT(*) AS points_inside_study_area
FROM gps_points
WHERE latitude BETWEEN 17.4302 AND 17.4504
  AND longitude BETWEEN 78.3640 AND 78.3934;


-- 10. Find points outside the study area
SELECT *
FROM gps_points
WHERE latitude NOT BETWEEN 17.4302 AND 17.4504
   OR longitude NOT BETWEEN 78.3640 AND 78.3934;


-- 11. Calculate spatial extent
SELECT ST_Extent(geom) AS gps_spatial_extent
FROM gps_points
WHERE geom IS NOT NULL;


-- 12. Device activity summary
SELECT
    device_id,
    COUNT(*) AS total_records,
    MIN(recorded_at) AS first_record,
    MAX(recorded_at) AS last_record
FROM gps_points
GROUP BY device_id
ORDER BY device_id;


-- 13. Calculate distance between consecutive GPS points
WITH ordered_points AS (
    SELECT
        device_id,
        recorded_at,
        geom,
        LAG(recorded_at) OVER (
            PARTITION BY device_id
            ORDER BY recorded_at
        ) AS previous_time,
        LAG(geom) OVER (
            PARTITION BY device_id
            ORDER BY recorded_at
        ) AS previous_geom
    FROM gps_points
)
SELECT
    device_id,
    previous_time,
    recorded_at AS current_time,
    EXTRACT(EPOCH FROM (recorded_at - previous_time))
        AS elapsed_seconds,
    ST_Distance(
        previous_geom::GEOGRAPHY,
        geom::GEOGRAPHY
    ) AS distance_meters
FROM ordered_points
WHERE previous_geom IS NOT NULL
  AND geom IS NOT NULL
ORDER BY device_id, current_time
LIMIT 100;


-- 14. Find GPS points within 500 metres of a sample location
-- Sample location only; not a verified retail location
SELECT
    record_id,
    device_id,
    ST_Distance(
        geom::GEOGRAPHY,
        ST_SetSRID(
            ST_MakePoint(78.38, 17.44),
            4326
        )::GEOGRAPHY
    ) AS distance_meters
FROM gps_points
WHERE ST_DWithin(
    geom::GEOGRAPHY,
    ST_SetSRID(
        ST_MakePoint(78.38, 17.44),
        4326
    )::GEOGRAPHY,
    500
)
ORDER BY distance_meters;


-- 15. Data quality summary
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT device_id) AS unique_devices,
    COUNT(*) FILTER (
        WHERE geom IS NULL OR ST_IsEmpty(geom)
    ) AS missing_geometry,
    COUNT(*) FILTER (
        WHERE latitude = 0 OR longitude = 0
    ) AS suspicious_zero_coordinates,
    COUNT(*) - COUNT(DISTINCT (device_id, recorded_at))
        AS duplicate_device_timestamp_records
FROM gps_points;


-- 16. Detect duplicate observations
SELECT
    device_id,
    latitude,
    longitude,
    recorded_at,
    COUNT(*) AS duplicate_count
FROM gps_points
GROUP BY device_id, latitude, longitude, recorded_at
HAVING COUNT(*) > 1;


-- 17. Spatial index verification
SELECT
    indexname,
    indexdef
FROM pg_indexes
WHERE tablename = 'gps_points';


-- 18. Final geometry readiness
SELECT
    COUNT(*) AS total_records,
    COUNT(*) FILTER (WHERE geom IS NOT NULL) AS geometry_created,
    COUNT(*) FILTER (WHERE geom IS NULL) AS geometry_missing
FROM gps_points;

/*
============================================================
END OF GEOPULSE SPATIAL FOUNDATION V2
============================================================
*/
