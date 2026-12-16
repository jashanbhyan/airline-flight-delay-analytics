USE airline_db;

CREATE TABLE IF NOT EXISTS flight_ml_features
STORED AS ORC
AS
SELECT
    month,
    day,
    day_of_week,
    airline,
    origin_airport,
    destination_airport,
    scheduled_departure,
    scheduled_time,
    distance,
    scheduled_arrival,
    is_delayed
FROM flights_orc_partitioned;