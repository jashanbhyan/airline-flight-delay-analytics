
USE airline_db;

SET hive.auto.convert.join=false;

INSERT OVERWRITE DIRECTORY '/airline_project/analytics/route'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','

SELECT
    f.origin_airport,
    origin.city AS origin_city,
    f.destination_airport,
    destination.city AS destination_city,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN f.is_delayed = '1' THEN 1 ELSE 0 END) AS delayed_flights,
    SUM(CASE WHEN f.is_delayed = '0' THEN 1 ELSE 0 END) AS on_time_or_early_flights,
    ROUND(
        100.0 * SUM(CASE WHEN f.is_delayed = '1' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS delay_percentage
FROM flights f
JOIN airports origin
    ON f.origin_airport = origin.iata_code
JOIN airports destination
    ON f.destination_airport = destination.iata_code
GROUP BY
    f.origin_airport,
    origin.city,
    f.destination_airport,
    destination.city
HAVING COUNT(*) >= 500;
