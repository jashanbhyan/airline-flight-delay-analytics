
USE airline_db;

INSERT OVERWRITE DIRECTORY '/airline_project/analytics/delay_comparison'
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','

SELECT
    CASE
        WHEN CAST(departure_delay AS DOUBLE) > 15
        THEN 'Delayed Departure'
        ELSE 'On-Time/Early Departure'
    END,

    CASE
        WHEN CAST(arrival_delay AS DOUBLE) > 15
        THEN 'Delayed Arrival'
        ELSE 'On-Time/Early Arrival'
    END,

    COUNT(*)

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
