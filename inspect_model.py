
import joblib

print("Loading final model...")

saved = joblib.load("models/final_sgd_model.joblib")

print("\nSaved package type:", type(saved))

if isinstance(saved, dict):
    print("\nPackage keys:", saved.keys())

    for key, value in saved.items():
        if key in ["feature_names", "features", "threshold"]:
            print(f"\n{key}:")
            print(value)

    model = saved.get("model")

    if model is not None:
        print("\nModel expected features:")
        print(model.feature_names_in_)

else:
    print("\nModel expected features:")
    print(saved.feature_names_in_)

print("\nInspection completed.")
