
import pandas as pd

input_path = r"dataset\ml\flight_ml_prepared.csv"

print("Loading prepared dataset...")
df = pd.read_csv(input_path)

print("Original shape:", df.shape)

# Chronological split
train_df = df[df["month"] <= 10].copy()
test_df = df[df["month"] >= 11].copy()

# Save datasets
train_df.to_csv(
    r"dataset\ml\train.csv",
    index=False
)

test_df.to_csv(
    r"dataset\ml\test.csv",
    index=False
)

print("\nTraining dataset:", train_df.shape)
print("Testing dataset:", test_df.shape)

print("\nTraining delayed percentage:",
      round(train_df["is_delayed"].mean() * 100, 2), "%")

print("Testing delayed percentage:",
      round(test_df["is_delayed"].mean() * 100, 2), "%")

print("\nTrain and test datasets saved successfully!")
