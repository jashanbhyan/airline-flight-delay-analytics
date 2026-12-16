
import pyarrow.orc as orc
import pandas as pd

# Location of exported Hive ORC data
file_path = (
    r"dataset\ml\flight_ml_features\000000_0"
)

# Read ORC file
table = orc.ORCFile(file_path).read()

# Convert to Pandas DataFrame
df = table.to_pandas()

# Basic inspection
print("Dataset loaded successfully!")
print("Shape:", df.shape)

print("\nFirst 5 records:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nTarget distribution:")
print(df["is_delayed"].value_counts())
