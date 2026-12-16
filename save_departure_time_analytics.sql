
USE airline_db;

INSERT OVERWRITE DIRECTORY '/airline_project/analytics/departure_time'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','

SELECT
    LPAD(
        CAST(FLOOR(CAST(scheduled_departure AS INT) / 100) AS STRING),
        2,
        '0'
    ) AS departure_hour,

    COUNT(*) AS total_flights,

    SUM(CASE
        WHEN is_delayed = '1' THEN 1
        ELSE 0
    END) AS delayed_flights,

    ROUND(
        100.0 * SUM(CASE
            WHEN is_delayed = '1' THEN 1
            ELSE 0
        END) / COUNT(*),
        2
    ) AS delay_percentage

FROM flights

WHERE scheduled_departure IS NOT NULL
  AND scheduled_departure != ''
  AND CAST(scheduled_departure AS INT) BETWEEN 0 AND 2359
  AND CAST(scheduled_departure AS INT) % 100 < 60

GROUP BY FLOOR(CAST(scheduled_departure AS INT) / 100);
