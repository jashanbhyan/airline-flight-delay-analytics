
import pandas as pd
import numpy as np

print("Loading prepared dataset...")

df = pd.read_csv(r"dataset\ml\flight_ml_prepared.csv")

# Convert scheduled arrival HHMM into hour and minute
arrival = df["scheduled_arrival"].astype("string").str.zfill(4)

arrival_hour = pd.to_numeric(arrival.str[:2], errors="coerce")
arrival_minute = pd.to_numeric(arrival.str[2:], errors="coerce")

# Convert both times into minutes after midnight
departure_minutes = (
    df["departure_hour"] * 60 + df["departure_minute"]
)

arrival_minutes = arrival_hour * 60 + arrival_minute

# Validate arrival clock times
valid_arrival = (
    arrival_hour.between(0, 23)
    & arrival_minute.between(0, 59)
)

df = df.loc[valid_arrival].copy()
departure_minutes = departure_minutes.loc[valid_arrival]
arrival_minutes = arrival_minutes.loc[valid_arrival]

# Cyclical time encoding
df["departure_time_sin"] = np.sin(
    2 * np.pi * departure_minutes / 1440
)

df["departure_time_cos"] = np.cos(
    2 * np.pi * departure_minutes / 1440
)

df["arrival_time_sin"] = np.sin(
    2 * np.pi * arrival_minutes / 1440
)

df["arrival_time_cos"] = np.cos(
    2 * np.pi * arrival_minutes / 1440
)

# Remove old time columns
df.drop(
    columns=[
        "scheduled_arrival",
        "departure_hour",
        "departure_minute"
    ],
    inplace=True
)

output_path = r"dataset\ml\flight_ml_engineered.csv"

df.to_csv(output_path, index=False)

print("\nFeature engineering completed!")
print("New shape:", df.shape)
print("\nNew columns:")
print(df.columns.tolist())
print("\nMissing values:")
print(df.isnull().sum())
print("\nSaved to:", output_path)
