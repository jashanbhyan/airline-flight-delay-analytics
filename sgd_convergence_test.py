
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

df = pd.read_csv(
    r"dataset\ml\train_historical.csv",
    usecols=selected_columns,
    low_memory=False
)

print("Dataset loaded:", df.shape)

sample_df, _ = train_test_split(
    df,
    train_size=100000,
    stratify=df[target],
    random_state=42
)

del df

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

results = []

for iterations in [15, 30, 50]:

    print(f"\nTraining SGD with max_iter={iterations}...")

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
                    max_iter=iterations,
                    tol=0.001,
                    class_weight="balanced",
                    random_state=42
                )
            )
        ]
    )

    model.fit(X_train, y_train)

    probabilities = model.predict_proba(X_val)[:, 1]

    precision, recall, thresholds = precision_recall_curve(
        y_val, probabilities
    )

    f1_scores = (
        2 * precision[:-1] * recall[:-1]
        / (precision[:-1] + recall[:-1] + 1e-10)
    )

    best_index = np.argmax(f1_scores)

    results.append({
        "Max Iterations": iterations,
        "Actual Iterations": model.named_steps[
            "classifier"
        ].n_iter_,
        "Threshold": thresholds[best_index],
        "Precision": precision[best_index],
        "Recall": recall[best_index],
        "F1 Score": f1_scores[best_index]
    })

    print("Actual iterations:", model.named_steps[
        "classifier"
    ].n_iter_)
    print("Best validation F1:", round(
        f1_scores[best_index], 4
    ))

    del model, preprocessor, probabilities

result_df = pd.DataFrame(results)

print("\nSGD CONVERGENCE COMPARISON")
print(result_df.round(4).to_string(index=False))

result_df.to_csv(
    r"dataset\ml\sgd_convergence_comparison.csv",
    index=False
)

print("\nConvergence comparison saved successfully!")

del X_train, X_val, y_train, y_val
