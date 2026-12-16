
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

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

del sample_df

print("Preparing Random Forest...")

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", "passthrough", numeric_features),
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
            RandomForestClassifier(
                n_estimators=100,
                max_depth=12,
                min_samples_leaf=10,
                max_features="sqrt",
                class_weight="balanced",
                n_jobs=2,
                random_state=42
            )
        )
    ]
)

print("Training Random Forest...")
model.fit(X, y)

print("Extracting feature importance...")

classifier = model.named_steps["classifier"]
importance_values = classifier.feature_importances_

encoded_names = (
    model.named_steps["preprocessor"]
    .get_feature_names_out()
)

# Group encoded categories into their original features
importance_dict = {}

for name, importance in zip(encoded_names, importance_values):

    if name.startswith("numeric__"):
        original_name = name.replace("numeric__", "", 1)

    elif name.startswith("categorical__airline"):
        original_name = "airline"

    elif name.startswith("categorical__route"):
        original_name = "route"

    else:
        original_name = name

    importance_dict[original_name] = (
        importance_dict.get(original_name, 0) + importance
    )

importance_df = pd.DataFrame({
    "Feature": list(importance_dict.keys()),
    "Importance": list(importance_dict.values())
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nFEATURE IMPORTANCE RANKING")
print(importance_df.to_string(index=False))

importance_df.to_csv(
    r"dataset\ml\feature_importance.csv",
    index=False
)

# Plot top 15 features
top_features = importance_df.head(15).sort_values(
    by="Importance",
    ascending=True
)

plt.figure(figsize=(11, 7))

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.xlabel("Importance Score")
plt.ylabel("Features")
plt.title("Random Forest - Flight Delay Feature Importance")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(
    r"dataset\ml\feature_importance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nFeature importance analysis completed!")
