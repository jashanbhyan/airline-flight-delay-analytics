import pandas as pd

results = {
    "Metric": [
        "Accuracy",
        "Delayed Precision",
        "Delayed Recall",
        "Delayed F1",
        "ROC-AUC",
        "PR-AUC"
    ],
    "Engineered Model": [
        0.68, 0.24, 0.40, 0.30, 0.6155, 0.2310
    ],
    "Historical Model": [
        0.66, 0.25, 0.47, 0.32, 0.6245, 0.2396
    ]
}

df = pd.DataFrame(results)

print("\nMODEL PERFORMANCE COMPARISON")
print(df.to_string(index=False))

df.to_csv(
    "dataset/ml/model_comparison.csv",
    index=False
)

print("\nComparison saved successfully!")