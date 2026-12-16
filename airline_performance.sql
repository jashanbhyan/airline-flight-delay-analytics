
USE airline_db;
SET hive.auto.convert.join=false;
SELECT
    a.airline_name,
    COUNT(*) AS total_flights,

    SUM(
        CASE
            WHEN f.is_delayed = '1' THEN 1
            ELSE 0
        END
    ) AS delayed_flights,

    SUM(
        CASE
            WHEN f.is_delayed = '0' THEN 1
            ELSE 0
        END
    ) AS on_time_or_early_flights,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN f.is_delayed = '1' THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS delay_percentage

FROM flights f

JOIN airlines a
    ON f.airline = a.iata_code

GROUP BY a.airline_name

ORDER BY delay_percentage DESC;
