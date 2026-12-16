
import pandas as pd
import gc

print("Loading full engineered dataset...")

df = pd.read_csv(
    r"dataset\ml\flight_ml_engineered.csv",
    dtype={
        "airline": "category",
        "route": "category",
        "month": "int8",
        "day": "int8",
        "day_of_week": "int8",
        "is_delayed": "int8"
    }
)

print("Dataset loaded:", df.shape)

# Extract airport codes from route
df["origin_airport"] = (
    df["route"].str.split("_").str[0].astype("category")
)

df["destination_airport"] = (
    df["route"].str.split("_").str[1].astype("category")
)

# Chronological date key (2015 dataset)
df["date_key"] = (
    df["month"].astype("int16") * 100 +
    df["day"].astype("int16")
)

# Calculate overall historical delay rate by day
print("\nCalculating global historical rates...")

global_daily = (
    df.groupby("date_key", observed=True)["is_delayed"]
    .agg(["count", "sum"])
    .reset_index()
    .sort_values("date_key")
)

global_daily["prior_count"] = (
    global_daily["count"].cumsum() - global_daily["count"]
)

global_daily["prior_delayed"] = (
    global_daily["sum"].cumsum() - global_daily["sum"]
)

global_daily["global_prior_rate"] = (
    global_daily["prior_delayed"] /
    global_daily["prior_count"].replace(0, pd.NA)
)

global_rates = global_daily[
    ["date_key", "global_prior_rate"]
]


def add_historical_rate(data, column, feature_name):

    print("\nCalculating:", feature_name)

    # Aggregate category statistics by day
    daily = (
        data.groupby(
            [column, "date_key"],
            observed=True
        )["is_delayed"]
        .agg(["count", "sum"])
        .reset_index()
    )

    daily = daily.sort_values(
        [column, "date_key"]
    )

    # Calculate category history BEFORE the current day
    daily["prior_count"] = (
        daily.groupby(column, observed=True)["count"].cumsum()
        - daily["count"]
    )

    daily["prior_delayed"] = (
        daily.groupby(column, observed=True)["sum"].cumsum()
        - daily["sum"]
    )

    # Add global historical rate as fallback
    daily = daily.merge(
        global_rates,
        on="date_key",
        how="left",
        sort=False
    )

    # Smooth category rate using global historical rate
    daily[feature_name] = (
        daily["prior_delayed"] +
        10 * daily["global_prior_rate"].fillna(0)
    ) / (
        daily["prior_count"] + 10
    )

    # Attach rates to individual flights
    lookup = daily[
        [column, "date_key", feature_name]
    ]

    data = data.merge(
        lookup,
        on=[column, "date_key"],
        how="left",
        sort=False
    )

    data[feature_name] = data[feature_name].fillna(0).astype("float32")

    del daily, lookup
    gc.collect()

    print("Completed:", feature_name)

    return data


# Generate four historical features
df = add_historical_rate(
    df, "airline", "airline_historical_delay_rate"
)

df = add_historical_rate(
    df, "route", "route_historical_delay_rate"
)

df = add_historical_rate(
    df, "origin_airport", "origin_historical_delay_rate"
)

df = add_historical_rate(
    df, "destination_airport",
    "destination_historical_delay_rate"
)

# Remove temporary date key
df = df.drop(columns=["date_key"])

print("\nChecking missing values...")
print(df.isnull().sum())

# Save as a separate dataset
output_path = r"dataset\ml\flight_ml_historical.csv"

print("\nSaving full historical dataset...")

df.to_csv(output_path, index=False)

print("\nFull-year historical feature engineering completed!")
print("Final shape:", df.shape)
print("Saved to:", output_path)
