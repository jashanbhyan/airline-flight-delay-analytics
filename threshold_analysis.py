
import pandas as pd
import numpy as np

from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)

print("Loading saved SGD predictions...")

df = pd.read_csv(
    r"dataset\ml\sgd_100k_test_predictions.csv"
)

y_true = df["actual"]
probabilities = df["predicted_probability"]

thresholds = [
    0.30, 0.35, 0.40, 0.45,
    0.453, 0.50, 0.55, 0.60, 0.65, 0.70
]

results = []

for threshold in thresholds:

    predictions = (
        probabilities >= threshold
    ).astype(int)

    precision = precision_score(
        y_true, predictions, zero_division=0
    )

    recall = recall_score(
        y_true, predictions, zero_division=0
    )

    f1 = f1_score(
        y_true, predictions, zero_division=0
    )

    results.append({
        "Threshold": threshold,
        "Precision": round(precision, 4),
        "Recall": round(recall, 4),
        "F1 Score": round(f1, 4)
    })

results_df = pd.DataFrame(results)

print("\nTHRESHOLD COMPARISON")
print(results_df.to_string(index=False))

results_df.to_csv(
    r"dataset\ml\threshold_comparison.csv",
    index=False
)

print("\nThreshold analysis saved successfully!")
