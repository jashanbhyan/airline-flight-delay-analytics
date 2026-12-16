
import pandas as pd

print("\n1. Airport lookup samples")

origin = pd.read_csv(
    "dataset/ml/lookups/origin_rates.csv"
)

destination = pd.read_csv(
    "dataset/ml/lookups/destination_rates.csv"
)

print("\nOrigin lookup:")
print(origin.head(10).to_string(index=False))

print("\nDestination lookup:")
print(destination.head(10).to_string(index=False))


print("\n2. Route lookup samples")

routes = pd.read_csv(
    "dataset/ml/lookups/route_rates.csv"
)

print(routes.head(10).to_string(index=False))


print("\n3. Original airport reference file")

airports = pd.read_csv(
    "dataset/raw/airports.csv"
)

print("Columns:", airports.columns.tolist())
print(airports.head(10).to_string(index=False))


print("\n4. Historical feature airport values")

historical = pd.read_csv(
    "dataset/ml/flight_ml_historical.csv",
    usecols=["origin_airport", "destination_airport", "route"],
    nrows=10
)

print(historical.to_string(index=False))
