
USE airline_db;

SELECT
    month,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN is_delayed = '1' THEN 1 ELSE 0 END) AS delayed_flights,
    ROUND(
        100.0 * SUM(CASE WHEN is_delayed = '1' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS delay_percentage
FROM flights
GROUP BY month
ORDER BY CAST(month AS INT);
