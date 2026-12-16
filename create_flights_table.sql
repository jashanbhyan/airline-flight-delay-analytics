
CREATE EXTERNAL TABLE IF NOT EXISTS airline_db.flights (
    year STRING,
    month STRING,
    day STRING,
    day_of_week STRING,
    airline STRING,
    flight_number STRING,
    tail_number STRING,
    origin_airport STRING,
    destination_airport STRING,
    scheduled_departure STRING,
    departure_time STRING,
    departure_delay STRING,
    taxi_out STRING,
    wheels_off STRING,
    scheduled_time STRING,
    elapsed_time STRING,
    air_time STRING,
    distance STRING,
    wheels_on STRING,
    taxi_in STRING,
    scheduled_arrival STRING,
    arrival_time STRING,
    arrival_delay STRING,
    diverted STRING,
    cancelled STRING,
    cancellation_reason STRING,
    air_system_delay STRING,
    security_delay STRING,
    airline_delay STRING,
    late_aircraft_delay STRING,
    weather_delay STRING,
    is_delayed STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/airline_project/processed/'
TBLPROPERTIES ('skip.header.line.count'='1');
