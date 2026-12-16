
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import (
    precision_recall_curve,
    confusion_matrix,
    classification_report,
    roc_auc_score,
    average_precision_score
)

print("Loading historical training dataset...")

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

selected_columns = numeric_features + categorical_features + [target]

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

print("Preparing improved SGD model...")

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

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            SGDClassifier(
                loss="log_loss",
                max_iter=30,
                tol=0.001,
                class_weight="balanced",
                random_state=42
            )
        )
    ]
)

print("Training improved SGD...")
model.fit(X_train, y_train)

print("Selecting validation threshold...")

val_probabilities = model.predict_proba(X_val)[:, 1]

precision, recall, thresholds = precision_recall_curve(
    y_val, val_probabilities
)

f1_scores = (
    2 * precision[:-1] * recall[:-1]
    / (precision[:-1] + recall[:-1] + 1e-10)
)

best_index = np.argmax(f1_scores)
best_threshold = float(thresholds[best_index])

print("\nVALIDATION RESULTS")
print("Actual iterations:",
      model.named_steps["classifier"].n_iter_)
print("Selected threshold:", round(best_threshold, 4))
print("Precision:", round(precision[best_index], 4))
print("Recall:", round(recall[best_index], 4))
print("F1 Score:", round(f1_scores[best_index], 4))

del X_train, X_val, y_train, y_val

print("\nLoading test dataset...")

test_df = pd.read_csv(
    r"dataset\ml\test_historical.csv",
    usecols=selected_columns,
    low_memory=False
)

X_test = test_df[numeric_features + categorical_features]
y_test = test_df[target]

print("Generating test predictions...")

test_probabilities = model.predict_proba(X_test)[:, 1]

test_predictions = (
    test_probabilities >= best_threshold
).astype(int)

print("\nTEST CONFUSION MATRIX")
print(confusion_matrix(y_test, test_predictions))

print("\nTEST CLASSIFICATION REPORT")
print(classification_report(y_test, test_predictions))

print("ROC-AUC:", round(
    roc_auc_score(y_test, test_probabilities), 4
))

print("PR-AUC:", round(
    average_precision_score(y_test, test_probabilities), 4
))

print("\nSaving improved model evaluation results...")

pd.DataFrame({
    "actual": y_test.to_numpy(),
    "predicted_probability": test_probabilities,
    "predicted": test_predictions
}).to_csv(
    r"dataset\ml\improved_sgd_test_predictions.csv",
    index=False
)

print("\nImproved SGD evaluation completed!")
