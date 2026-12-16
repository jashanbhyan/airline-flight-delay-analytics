
USE airline_db;

SET hive.auto.convert.join=false;

INSERT OVERWRITE DIRECTORY '/airline_project/analytics/airport'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
SELECT
    a.airport_name,
    a.city,
    a.state,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN f.is_delayed = '1' THEN 1 ELSE 0 END) AS delayed_flights,
    SUM(CASE WHEN f.is_delayed = '0' THEN 1 ELSE 0 END) AS on_time_or_early_flights,
    ROUND(
        100.0 * SUM(CASE WHEN f.is_delayed = '1' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS delay_percentage
FROM flights f
JOIN airports a
    ON f.origin_airport = a.iata_code
GROUP BY
    a.airport_name,
    a.city,
    a.state;
