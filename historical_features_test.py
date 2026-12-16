
import pandas as pd

print("Loading engineered dataset...")

df = pd.read_csv(r"dataset\ml\flight_ml_engineered.csv")

# Small experimental dataset: January and February
df = df[df["month"] <= 2].copy()

# Extract origin and destination from route
df["origin_airport"] = df["route"].str.split("_").str[0]
df["destination_airport"] = df["route"].str.split("_").str[1]

# Create chronological date key
df["date_key"] = df["month"] * 100 + df["day"]

df = df.sort_values(
    ["month", "day"]
).reset_index(drop=True)

print("Experimental dataset:", df.shape)


def add_historical_rate(data, column, feature_name):

    print("Calculating:", feature_name)

    # Daily overall historical delay rate
    global_daily = (
        data.groupby("date_key")["is_delayed"]
        .agg(["count", "sum"])
        .reset_index()
        .sort_values("date_key")
    )

    global_daily["prior_count"] = (
        global_daily["count"].cumsum() -
        global_daily["count"]
    )

    global_daily["prior_delayed"] = (
        global_daily["sum"].cumsum() -
        global_daily["sum"]
    )

    global_daily["global_prior_rate"] = (
        global_daily["prior_delayed"] /
        global_daily["prior_count"].replace(0, pd.NA)
    )

    # Daily statistics for each airline/route/airport
    daily = (
        data.groupby([column, "date_key"])["is_delayed"]
        .agg(["count", "sum"])
        .reset_index()
        .sort_values(["date_key", column])
    )

    daily["prior_count"] = (
        daily.groupby(column)["count"].cumsum() -
        daily["count"]
    )

    daily["prior_delayed"] = (
        daily.groupby(column)["sum"].cumsum() -
        daily["sum"]
    )

    # Add global historical rate as fallback
    daily = daily.merge(
        global_daily[["date_key", "global_prior_rate"]],
        on="date_key",
        how="left"
    )

    # Smooth category rate using global historical rate
    daily[feature_name] = (
        daily["prior_delayed"] +
        10 * daily["global_prior_rate"].fillna(0)
    ) / (
        daily["prior_count"] + 10
    )

    # First day: no historical information available
    daily[feature_name] = daily[feature_name].fillna(0)

    # Attach historical rates to original flights
    data = data.merge(
        daily[[column, "date_key", feature_name]],
        on=[column, "date_key"],
        how="left"
    )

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

# Save experimental dataset
df.to_csv(
    r"dataset\ml\historical_features_test.csv",
    index=False
)

print("\nHistorical feature engineering completed!")

print("\nNew features:")
print([
    "airline_historical_delay_rate",
    "route_historical_delay_rate",
    "origin_historical_delay_rate",
    "destination_historical_delay_rate"
])

print("\nMissing values:")
print(df.isnull().sum())

print("\nSample historical rates:")
print(
    df[[
        "airline",
        "route",
        "airline_historical_delay_rate",
        "route_historical_delay_rate"
    ]].head(10)
)

print("\nSaved to: dataset\\ml\\historical_features_test.csv")
