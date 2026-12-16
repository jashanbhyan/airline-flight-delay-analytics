
import pandas as pd

print("Loading engineered dataset...")

df = pd.read_csv(r"dataset\ml\flight_ml_engineered.csv")

print("Dataset shape:", df.shape)

# Chronological split
train_df = df[df["month"] <= 10]
test_df = df[df["month"] >= 11]

# Save new datasets
train_df.to_csv(
    r"dataset\ml\train_engineered.csv",
    index=False
)

test_df.to_csv(
    r"dataset\ml\test_engineered.csv",
    index=False
)

print("\nTraining shape:", train_df.shape)
print("Testing shape:", test_df.shape)

print("\nTraining delay percentage:",
      round(train_df["is_delayed"].mean() * 100, 2), "%")

print("Testing delay percentage:",
      round(test_df["is_delayed"].mean() * 100, 2), "%")

print("\nEngineered train/test datasets saved!")
