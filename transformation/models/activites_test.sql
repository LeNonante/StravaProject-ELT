{{ config(materialized='view') }}

SELECT
    activity_id,
    athlete_name,
    TIMESTAMP(JSON_VALUE(raw_data, '$.start_date')) as start_date,
    CAST(JSON_VALUE(raw_data, '$.distance') AS FLOAT64) / 1000 as distance_km,
    CAST(JSON_VALUE(raw_data, '$.moving_time') AS INT64) / 60 as duration_min,
    JSON_VALUE(raw_data, '$.type') as sport_type
FROM `dashboardstrava-grafana.strava_data.test_table_aurelien`