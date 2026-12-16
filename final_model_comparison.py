
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import SGDClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    precision_recall_curve,
    precision_score,
    recall_score,
    f1_score,
    accuracy_score,
    roc_auc_score,
    average_precision_score
)

numeric_features = [
    "month", "day", "day_of_week",
    "scheduled_time", "distance",
    "departure_time_sin", "departure_time_cos",
    "arrival_time_sin", "arrival_time_cos",
    "airline_historical_delay_rate",
    "route_historical_delay_rate",
    "origin_historical_delay_rate",
    "destination_historical_delay_rate"
]

categorical_features = ["airline", "route"]
target = "is_delayed"

selected_columns = (
    numeric_features + categorical_features + [target]
)

print("Loading training data...")

train_df = pd.read_csv(
    r"dataset\ml\train_historical.csv",
    usecols=selected_columns,
    low_memory=False
)

sample_df, _ = train_test_split(
    train_df,
    train_size=100000,
    stratify=train_df[target],
    random_state=42
)

del train_df

X = sample_df[numeric_features + categorical_features]
y = sample_df[target]

X_train, X_val, y_train, y_val = train_test_split(
    X, y,
    test_size=0.20,
    stratify=y,
    random_state=42
)

del sample_df, X, y

print("Loading test data...")

test_df = pd.read_csv(
    r"dataset\ml\test_historical.csv",
    usecols=selected_columns,
    low_memory=False
)

X_test = test_df[numeric_features + categorical_features]
y_test = test_df[target]

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", StandardScaler(), numeric_features),
        (
            "categorical",
            OneHotEncoder(
                handle_unknown="ignore",
                dtype=np.float32
            ),
            categorical_features
        )
    ]
)

models = {
    "SGD": SGDClassifier(
        loss="log_loss",
        max_iter=15,
        tol=0.001,
        class_weight="balanced",
        random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=12,
        min_samples_leaf=10,
        max_features="sqrt",
        class_weight="balanced",
        n_jobs=2,
        random_state=42
    )
}

results = []

for name, classifier in models.items():

    print(f"\nTraining {name}...")

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", classifier)
        ]
    )

    model.fit(X_train, y_train)

    val_probabilities = model.predict_proba(X_val)[:, 1]

    precision, recall, thresholds = precision_recall_curve(
        y_val, val_probabilities
    )

    f1_scores = (
        2 * precision[:-1] * recall[:-1]
        / (precision[:-1] + recall[:-1] + 1e-10)
    )

    best_index = np.argmax(f1_scores)
    threshold = float(thresholds[best_index])

    print("Validation threshold:", round(threshold, 4))
    print("Validation F1:", round(f1_scores[best_index], 4))

    print(f"Evaluating {name} on test data...")

    probabilities = model.predict_proba(X_test)[:, 1]
    predictions = (probabilities >= threshold).astype(int)

    results.append({
        "Model": name,
        "Threshold": threshold,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "Recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, predictions, zero_division=0
        ),
        "ROC-AUC": roc_auc_score(y_test, probabilities),
        "PR-AUC": average_precision_score(y_test, probabilities)
    })

    print(f"{name} evaluation completed.")

    del model, probabilities, predictions

comparison = pd.DataFrame(results)

print("\nFINAL MODEL COMPARISON")
print(comparison.round(4).to_string(index=False))

comparison.to_csv(
    r"dataset\ml\final_model_comparison.csv",
    index=False
)

print("\nComparison saved to:")
print("dataset\\ml\\final_model_comparison.csv")
