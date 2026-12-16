
import pandas as pd
import os

print("Loading historical dataset...")

df = pd.read_csv(
    r"dataset\ml\flight_ml_historical.csv",
    usecols=[
        "airline",
        "route",
        "origin_airport",
        "destination_airport",
        "airline_historical_delay_rate",
        "route_historical_delay_rate",
        "origin_historical_delay_rate",
        "destination_historical_delay_rate"
    ],
    low_memory=False
)

output_dir = "dataset/ml/lookups"
os.makedirs(output_dir, exist_ok=True)

lookups = {
    "airline_rates.csv": (
        "airline", "airline_historical_delay_rate"
    ),
    "route_rates.csv": (
        "route", "route_historical_delay_rate"
    ),
    "origin_rates.csv": (
        "origin_airport", "origin_historical_delay_rate"
    ),
    "destination_rates.csv": (
        "destination_airport", "destination_historical_delay_rate"
    )
}

for filename, (key, rate) in lookups.items():

    lookup_df = (
        df.groupby(key, dropna=False)[rate]
        .last()
        .reset_index()
    )

    lookup_df.to_csv(
        os.path.join(output_dir, filename),
        index=False
    )

    print(f"Created {filename}: {len(lookup_df)} entries")

print("\nAll lookup files created successfully.")
