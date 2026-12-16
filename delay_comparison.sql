
USE airline_db;

SELECT
    CASE
        WHEN CAST(departure_delay AS DOUBLE) > 15
            THEN 'Delayed Departure'
        ELSE 'On-Time/Early Departure'
    END AS departure_status,

    CASE
        WHEN CAST(arrival_delay AS DOUBLE) > 15
            THEN 'Delayed Arrival'
        ELSE 'On-Time/Early Arrival'
    END AS arrival_status,

    COUNT(*) AS total_flights,

    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (),
        2
    ) AS percentage_of_flights

FROM flights

WHERE departure_delay IS NOT NULL
  AND departure_delay != ''
  AND arrival_delay IS NOT NULL
  AND arrival_delay != ''

GROUP BY
    CASE
        WHEN CAST(departure_delay AS DOUBLE) > 15
            THEN 'Delayed Departure'
        ELSE 'On-Time/Early Departure'
    END,

    CASE
        WHEN CAST(arrival_delay AS DOUBLE) > 15
            THEN 'Delayed Arrival'
        ELSE 'On-Time/Early Arrival'
    END;
