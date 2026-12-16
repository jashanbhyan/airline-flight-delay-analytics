
import pandas as pd
import os

folder = "dataset/ml/lookups"

files = {
    "Airlines": "airline_rates.csv",
    "Routes": "route_rates.csv",
    "Origin Airports": "origin_rates.csv",
    "Destination Airports": "destination_rates.csv"
}

for name, filename in files.items():

    path = os.path.join(folder, filename)
    df = pd.read_csv(path)

    rate_column = df.columns[1]

    print("\n", "=" * 45)
    print(name)
    print("=" * 45)

    print("Entries:", len(df))
    print("Missing values:", df.isnull().sum().sum())
    print("Minimum rate:", round(df[rate_column].min(), 4))
    print("Maximum rate:", round(df[rate_column].max(), 4))
    print("Average rate:", round(df[rate_column].mean(), 4))

    if name == "Airlines":
        print("\nAvailable airlines:")
        print(df.to_string(index=False))

    if name == "Origin Airports":
        print("\nSample airports:")
        print(df.head(10).to_string(index=False))

print("\nLookup verification completed.")
