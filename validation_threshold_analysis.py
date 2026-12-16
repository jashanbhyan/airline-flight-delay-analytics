
import pandas as pd
from sklearn.metrics import precision_score, recall_score, f1_score

print("Loading validation predictions...")

df = pd.read_csv(
    r"dataset\ml\sgd_100k_validation_predictions.csv"
)

y_true = df["actual"]
probabilities = df["predicted_probability"]

thresholds = [
    0.30, 0.35, 0.40, 0.45, 0.453,
    0.50, 0.55, 0.60, 0.65, 0.70
]

results = []

for threshold in thresholds:
    predictions = (probabilities >= threshold).astype(int)

    results.append({
        "Threshold": threshold,
        "Precision": precision_score(y_true, predictions),
        "Recall": recall_score(y_true, predictions),
        "F1 Score": f1_score(y_true, predictions)
    })

result_df = pd.DataFrame(results)

print("\nVALIDATION THRESHOLD COMPARISON")
print(result_df.round(4).to_string(index=False))

result_df.to_csv(
    r"dataset\ml\validation_threshold_comparison.csv",
    index=False
)

print("\nValidation threshold analysis saved successfully!")
