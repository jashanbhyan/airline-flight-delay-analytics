
import pandas as pd

df = pd.read_csv(
    r"dataset\ml\historical_features_test.csv"
)

historical_features = [
    "airline_historical_delay_rate",
    "route_historical_delay_rate",
    "origin_historical_delay_rate",
    "destination_historical_delay_rate"
]

print("Historical feature statistics:\n")

print(
    df[historical_features].describe().round(4)
)

print("\nPercentage of non-zero values:\n")

for feature in historical_features:
    percentage = (df[feature] > 0).mean() * 100

    print(
        feature,
        ":", round(percentage, 2), "%"
    )

print("\nHistorical rates by day:\n")

print(
    df.groupby(["month", "day"])[
        historical_features
    ].mean().head(10).round(4)
)

print("\nValidation completed!")
