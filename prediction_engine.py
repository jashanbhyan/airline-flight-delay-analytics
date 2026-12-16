
import joblib
import pandas as pd
import numpy as np

from datetime import datetime


# --------------------------------------------------
# LOAD MODEL
# --------------------------------------------------

print("Loading saved prediction model...")

saved_package = joblib.load(
    "models/final_sgd_model.joblib"
)

model = saved_package["model"]
threshold = saved_package["threshold"]

print("Model loaded. Threshold:", round(threshold, 4))


# --------------------------------------------------
# LOAD HISTORICAL LOOKUPS
# --------------------------------------------------

LOOKUP_DIR = "dataset/ml/lookups"

airline_rates = pd.read_csv(
    f"{LOOKUP_DIR}/airline_rates.csv"
).set_index("airline")[
    "airline_historical_delay_rate"
].to_dict()

route_rates = pd.read_csv(
    f"{LOOKUP_DIR}/route_rates.csv"
).set_index("route")[
    "route_historical_delay_rate"
].to_dict()

origin_rates = pd.read_csv(
    f"{LOOKUP_DIR}/origin_rates.csv"
).set_index("origin_airport")[
    "origin_historical_delay_rate"
].to_dict()

destination_rates = pd.read_csv(
    f"{LOOKUP_DIR}/destination_rates.csv"
).set_index("destination_airport")[
    "destination_historical_delay_rate"
].to_dict()


# --------------------------------------------------
# DATE FEATURE CALCULATION
# --------------------------------------------------

def get_date_features(date_string):

    flight_date = datetime.strptime(
        date_string, "%Y-%m-%d"
    ).date()

    return {
        "month": flight_date.month,
        "day": flight_date.day,
        "day_of_week": flight_date.weekday() + 1
    }


# --------------------------------------------------
# TIME FEATURE CALCULATION
# --------------------------------------------------

def time_features(time_string):

    flight_time = datetime.strptime(
        time_string, "%H:%M"
    )

    minutes = (
        flight_time.hour * 60
        + flight_time.minute
    )

    angle = 2 * np.pi * minutes / 1440

    return np.sin(angle), np.cos(angle)


# --------------------------------------------------
# PREDICTION FUNCTION
# --------------------------------------------------

def predict_flight(
    airline,
    origin,
    destination,
    flight_date,
    departure_time,
    arrival_time,
    distance
):

    # Clean input values
    airline = str(airline).upper().strip()
    origin = str(origin).upper().strip()
    destination = str(destination).upper().strip()

    # Validate airport codes
    if len(origin) != 3 or len(destination) != 3:
        raise ValueError("Airport codes must contain 3 letters.")

    if origin == destination:
        raise ValueError("Origin and destination cannot be the same.")

    # Validate distance
    distance = float(distance)

    if not np.isfinite(distance) or distance <= 0:
        raise ValueError("Distance must be a positive number.")

    # Calculate date features automatically
    date_features = get_date_features(flight_date)

    month = date_features["month"]
    day = date_features["day"]
    day_of_week = date_features["day_of_week"]

    # Calculate route
    route = f"{origin}_{destination}"

    # Calculate time features
    departure_sin, departure_cos = time_features(
        departure_time
    )

    arrival_sin, arrival_cos = time_features(
        arrival_time
    )

    # Retrieve historical reference rates
    airline_rate = airline_rates.get(
        airline, 0.1823
    )

    route_rate = route_rates.get(
        route, 0.1589
    )

    origin_rate = origin_rates.get(
        origin, 0.1315
    )

    destination_rate = destination_rates.get(
        destination, 0.1499
    )

    # Build model input
    flight = pd.DataFrame([{
        "month": month,
        "day": day,
        "day_of_week": day_of_week,
        "scheduled_time": (
            int(departure_time[:2]) * 100
            + int(departure_time[3:])
        ),
        "distance": distance,
        "departure_time_sin": departure_sin,
        "departure_time_cos": departure_cos,
        "arrival_time_sin": arrival_sin,
        "arrival_time_cos": arrival_cos,
        "airline_historical_delay_rate": airline_rate,
        "route_historical_delay_rate": route_rate,
        "origin_historical_delay_rate": origin_rate,
        "destination_historical_delay_rate": destination_rate,
        "airline": airline,
        "route": route
    }])

    # Predict delay probability
    probability = model.predict_proba(
        flight
    )[0][1]

    prediction = (
        "Delayed"
        if probability >= threshold
        else "Not Delayed"
    )

    return {
        "flight_date": flight_date,
        "day_of_week": day_of_week,
        "airline": airline,
        "route": route,
        "delay_probability": round(
            float(probability) * 100, 2
        ),
        "threshold": round(
            float(threshold) * 100, 2
        ),
        "prediction": prediction
    }


# --------------------------------------------------
# BASIC TEST
# --------------------------------------------------

if __name__ == "__main__":

    result = predict_flight(
        airline="NK",
        origin="LAS",
        destination="MSP",
        flight_date="2015-12-17",
        departure_time="08:00",
        arrival_time="13:00",
        distance=1299
    )

    print("\nSAMPLE FLIGHT PREDICTION")

    for key, value in result.items():
        print(f"{key}: {value}")
