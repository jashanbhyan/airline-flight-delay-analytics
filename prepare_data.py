
import pyarrow.orc as orc
import pandas as pd

# 1. Load ORC data
file_path = r"dataset\ml\flight_ml_features\000000_0"
table = orc.ORCFile(file_path).read()
df = table.to_pandas()

print("Original shape:", df.shape)

# 2. Convert numeric columns
numeric_columns = [
    "month",
    "day",
    "day_of_week",
    "scheduled_time",
    "distance",
    "scheduled_arrival",
    "is_delayed"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 3. Convert scheduled departure HHMM into hour/minute
departure = df["scheduled_departure"].astype("string").str.strip()

# Handle values such as 5, 45, 530 and 1730
departure = departure.str.zfill(4)

df["departure_hour"] = pd.to_numeric(
    departure.str[:2], errors="coerce"
)

df["departure_minute"] = pd.to_numeric(
    departure.str[2:], errors="coerce"
)

# 4. Create route feature
df["route"] = (
    df["origin_airport"].astype(str)
    + "_"
    + df["destination_airport"].astype(str)
)

# 5. Remove original columns replaced by engineered features
df.drop(
    columns=[
        "scheduled_departure",
        "origin_airport",
        "destination_airport"
    ],
    inplace=True
)

# 6. Remove rows with invalid required values
df.dropna(
    subset=[
        "month",
        "day",
        "day_of_week",
        "scheduled_time",
        "distance",
        "departure_hour",
        "departure_minute",
        "is_delayed"
    ],
    inplace=True
)

print("\nPrepared shape:", df.shape)
print("\nSample records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nTarget distribution:")
print(df["is_delayed"].value_counts())

# 7. Save processed dataset
output_path = r"dataset\ml\flight_ml_prepared.csv"

df.to_csv(output_path, index=False)

print("\nSaved to:", output_path)
