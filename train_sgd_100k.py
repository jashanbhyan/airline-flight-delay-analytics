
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

print("Training dataset shape:", train_df.shape)

sample_df, _ = train_test_split(
    train_df,
    train_size=100000,
    stratify=train_df[target],
    random_state=42
)

del train_df

print("Training sample shape:", sample_df.shape)

X = sample_df[numeric_features + categorical_features]
y = sample_df[target]

X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.20,
    stratify=y,
    random_state=42
)

del sample_df, X, y

print("Preparing SGD model...")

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
                max_iter=15,
                tol=0.001,
                class_weight="balanced",
                random_state=42
            )
        )
    ]
)

print("Training SGD model...")
model.fit(X_train, y_train)

print("Training completed!")

val_probabilities = model.predict_proba(X_val)[:, 1]
# Save validation probabilities for threshold analysis
pd.DataFrame({
    "actual": y_val.to_numpy(),
    "predicted_probability": val_probabilities
}).to_csv(
    r"dataset\ml\sgd_100k_validation_predictions.csv",
    index=False
)

print("Validation probabilities saved successfully!")

precision, recall, thresholds = precision_recall_curve(
    y_val, val_probabilities
)

f1_scores = (
    2 * precision[:-1] * recall[:-1]
    / (precision[:-1] + recall[:-1] + 1e-10)
)

best_index = np.argmax(f1_scores)
best_threshold = thresholds[best_index]

print("\nBest validation threshold:", round(best_threshold, 4))
print("Validation precision:", round(precision[best_index], 4))
print("Validation recall:", round(recall[best_index], 4))
print("Validation F1:", round(f1_scores[best_index], 4))

del X_train, X_val, y_train, y_val

print("\nLoading test dataset...")

test_df = pd.read_csv(
    r"dataset\ml\test_historical.csv",
    usecols=selected_columns,
    low_memory=False
)

X_test = test_df[numeric_features + categorical_features]
y_test = test_df[target]

print("Generating test probabilities...")

test_probabilities = model.predict_proba(X_test)[:, 1]

# Save probabilities for threshold analysis
pd.DataFrame({
    "actual": y_test.to_numpy(),
    "predicted_probability": test_probabilities
}).to_csv(
    r"dataset\ml\sgd_100k_test_predictions.csv",
    index=False
)

print("Test probabilities saved successfully!")
print("Test dataset shape:", test_df.shape)

# Apply the validation-selected threshold
test_predictions = (
    test_probabilities >= best_threshold
).astype(int)

print("\nTEST CONFUSION MATRIX:")
print(confusion_matrix(y_test, test_predictions))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, test_predictions))

print("ROC-AUC:", round(
    roc_auc_score(y_test, test_probabilities), 4
))

print("PR-AUC:", round(
    average_precision_score(y_test, test_probabilities), 4
))

print("\n100K SGD evaluation completed!")
