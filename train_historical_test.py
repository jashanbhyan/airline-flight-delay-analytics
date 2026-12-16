
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import SGDClassifier

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_recall_curve,
    roc_auc_score,
    average_precision_score
)

print("Loading historical feature dataset...")

df = pd.read_csv(
    r"dataset\ml\historical_features_test.csv"
)

# January = training, February = testing
train_df = df[df["month"] == 1].copy()
test_df = df[df["month"] == 2].copy()

print("January training data:", train_df.shape)
print("February testing data:", test_df.shape)

# Sample January training data
train_sample, _ = train_test_split(
    train_df,
    train_size=300000,
    random_state=42,
    stratify=train_df["is_delayed"]
)

# Features
numeric_features = [
    "day",
    "day_of_week",
    "scheduled_time",
    "distance",
    "departure_time_sin",
    "departure_time_cos",
    "arrival_time_sin",
    "arrival_time_cos",
    "airline_historical_delay_rate",
    "route_historical_delay_rate",
    "origin_historical_delay_rate",
    "destination_historical_delay_rate"
]

categorical_features = ["airline", "route"]

features = numeric_features + categorical_features

# Training and validation split
X_train, X_val, y_train, y_val = train_test_split(
    train_sample[features],
    train_sample["is_delayed"],
    test_size=0.2,
    random_state=42,
    stratify=train_sample["is_delayed"]
)

X_test = test_df[features]
y_test = test_df["is_delayed"]

# Preprocessing
preprocessor = ColumnTransformer([
    ("numeric", StandardScaler(), numeric_features),
    ("categorical", OneHotEncoder(handle_unknown="ignore"),
     categorical_features)
])

# Model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", SGDClassifier(
        loss="log_loss",
        max_iter=15,
        tol=0.001,
        class_weight="balanced",
        random_state=42
    ))
])

print("\nTraining historical-feature model...")
model.fit(X_train, y_train)

# Threshold selection on January validation data
print("\nSelecting threshold...")

val_probabilities = model.predict_proba(X_val)[:, 1]

precision, recall, thresholds = precision_recall_curve(
    y_val, val_probabilities
)

f1_scores = (
    2 * precision[:-1] * recall[:-1]
    / (precision[:-1] + recall[:-1] + 1e-10)
)

best_index = f1_scores.argmax()
best_threshold = thresholds[best_index]

print("Selected threshold:", round(best_threshold, 4))
print("Validation F1:", round(f1_scores[best_index], 4))

# February evaluation
print("\nEvaluating February test data...")

test_probabilities = model.predict_proba(X_test)[:, 1]

test_predictions = (
    test_probabilities >= best_threshold
).astype(int)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, test_predictions))

print("\nClassification Report:")
print(classification_report(y_test, test_predictions))

print("ROC-AUC:", round(
    roc_auc_score(y_test, test_probabilities), 4
))

print("PR-AUC:", round(
    average_precision_score(y_test, test_probabilities), 4
))

print("\nHistorical model experiment completed!")
