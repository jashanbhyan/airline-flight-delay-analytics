
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r"dataset\ml\threshold_comparison.csv"
)

plt.figure(figsize=(10, 6))

plt.plot(
    df["Threshold"],
    df["Precision"],
    marker="o",
    label="Precision"
)

plt.plot(
    df["Threshold"],
    df["Recall"],
    marker="o",
    label="Recall"
)

plt.plot(
    df["Threshold"],
    df["F1 Score"],
    marker="o",
    label="F1 Score"
)

plt.xlabel("Classification Threshold")
plt.ylabel("Score")
plt.title("SGD Model - Threshold Performance")
plt.legend()
plt.grid(True)

plt.savefig(
    r"dataset\ml\threshold_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Threshold graph saved successfully!")

