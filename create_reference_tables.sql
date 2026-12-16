
CREATE EXTERNAL TABLE IF NOT EXISTS airline_db.airlines (
    iata_code STRING,
    airline_name STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/airline_project/reference/airlines/'
TBLPROPERTIES ('skip.header.line.count'='1');


CREATE EXTERNAL TABLE IF NOT EXISTS airline_db.airports (
    iata_code STRING,
    airport_name STRING,
    city STRING,
    state STRING,
    country STRING,
    latitude STRING,
    longitude STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/airline_project/reference/airports/'
TBLPROPERTIES ('skip.header.line.count'='1');
