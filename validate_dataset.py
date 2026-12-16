
import csv
import os

file_path = r"dataset\processed\flights_for_prediction.csv"

total = 0
delayed = 0
not_delayed = 0
cancelled = 0
missing_targets = 0
invalid_targets = 0

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    print("Columns:", len(reader.fieldnames))
    print("IS_DELAYED column exists:", "IS_DELAYED" in reader.fieldnames)

    for row in reader:
        total += 1

        if row["CANCELLED"] == "1":
            cancelled += 1

        target = row["IS_DELAYED"]

        if target == "":
            missing_targets += 1
        elif target == "1":
            delayed += 1
        elif target == "0":
            not_delayed += 1
        else:
            invalid_targets += 1

print("\n========== VALIDATION REPORT ==========")
print("Total records:", total)
print("Delayed flights:", delayed)
print("Non-delayed flights:", not_delayed)
print("Cancelled flights remaining:", cancelled)
print("Missing targets:", missing_targets)
print("Invalid targets:", invalid_targets)
print("File size (MB):", round(os.path.getsize(file_path) / (1024 * 1024), 2))
