
USE airline_db;

INSERT OVERWRITE DIRECTORY '/airline_project/analytics/weekly'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','

SELECT
    day_of_week,

    CASE CAST(day_of_week AS INT)
        WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'
        WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'
        WHEN 5 THEN 'Friday'
        WHEN 6 THEN 'Saturday'
        WHEN 7 THEN 'Sunday'
    END AS weekday_name,

    COUNT(*) AS total_flights,

    SUM(CASE WHEN is_delayed = '1' THEN 1 ELSE 0 END)
        AS delayed_flights,

    ROUND(
        100.0 * SUM(CASE WHEN is_delayed = '1' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS delay_percentage

FROM flights
GROUP BY day_of_week;
