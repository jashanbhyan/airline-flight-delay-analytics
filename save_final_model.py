
import os
import joblib
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import precision_recall_curve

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

print("Dataset shape:", train_df.shape)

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
    X,
    y,
    test_size=0.20,
    stratify=y,
    random_state=42
)

del sample_df, X, y

print("Preparing final SGD pipeline...")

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

print("Selecting threshold using validation data...")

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

print("Selected threshold:", round(best_threshold, 4))
print("Validation F1:", round(f1_scores[best_index], 4))

# Save complete model and configuration
os.makedirs("models", exist_ok=True)

model_package = {
    "model": model,
    "threshold": best_threshold,
    "numeric_features": numeric_features,
    "categorical_features": categorical_features,
    "target": target,
    "model_name": "SGDClassifier",
    "training_sample_size": 100000
}

joblib.dump(
    model_package,
    r"models\final_sgd_model.joblib",
    compress=3
)

print("\nFinal model saved successfully!")
print("Location: models\\final_sgd_model.joblib")

del X_train, X_val, y_train, y_val

print("\nModel packaging completed!")
