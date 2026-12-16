
import joblib
import pandas as pd

print("Loading saved model...")

package = joblib.load(
    r"models\final_sgd_model.joblib"
)

model = package["model"]
threshold = package["threshold"]

numeric_features = package["numeric_features"]
categorical_features = package["categorical_features"]

print("Model loaded successfully!")
print("Threshold:", round(threshold, 4))

print("\nLoading sample flight records...")

df = pd.read_csv(
    r"dataset\ml\test_historical.csv",
    usecols=numeric_features + categorical_features
)

sample = df.head(10)

print("Generating predictions...")

probabilities = model.predict_proba(sample)[:, 1]

predictions = (probabilities >= threshold).astype(int)

results = sample.copy()

results["delay_probability"] = probabilities
results["prediction"] = predictions

results["prediction_label"] = results["prediction"].map({
    0: "Not Delayed",
    1: "Delayed"
})

print("\nSAMPLE FLIGHT PREDICTIONS")
print(
    results[
        ["airline", "route", "delay_probability",
         "prediction_label"]
    ].to_string(index=False)
)

print("\nSaved model prediction test completed!")
