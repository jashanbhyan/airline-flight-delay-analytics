
import pandas as pd

df = pd.read_csv(
    r"dataset\ml\flight_ml_prepared.csv",
    usecols=["month", "day", "is_delayed"]
)

print("Flights per month:")
print(df.groupby("month").size())

print("\nDelayed percentage per month:")
print(
    df.groupby("month")["is_delayed"]
      .mean()
      .mul(100)
      .round(2)
)

print("\nTotal records:", len(df))
