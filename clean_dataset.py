
import csv
import os

input_file = r"dataset\raw\flights.csv"
output_file = r"dataset\processed\flights_for_prediction.csv"

os.makedirs(os.path.dirname(output_file), exist_ok=True)

total = 0
kept = 0
cancelled = 0
missing_delay = 0
malformed = 0
delayed = 0
early = 0

with open(input_file, "r", newline="", encoding="utf-8") as source, \
     open(output_file, "w", newline="", encoding="utf-8") as destination:

    reader = csv.DictReader(source)
    fieldnames = reader.fieldnames + ["IS_DELAYED"]

    writer = csv.DictWriter(destination, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        total += 1

        if not row.get("CANCELLED") or not row.get("DEPARTURE_DELAY"):
            if row.get("CANCELLED") == "1":
                cancelled += 1
            else:
                missing_delay += 1
            continue

        if row["CANCELLED"] == "1":
            cancelled += 1
            continue

        try:
            delay = float(row["DEPARTURE_DELAY"])
        except ValueError:
            malformed += 1
            continue

        row["IS_DELAYED"] = 1 if delay > 15 else 0

        if delay > 15:
            delayed += 1

        if delay < 0:
            early += 1

        writer.writerow(row)
        kept += 1

        if total % 500000 == 0:
            print(f"Processed {total:,} records...")

print("\n========== CLEANING REPORT ==========")
print("Total records:", total)
print("Cancelled excluded:", cancelled)
print("Missing delay excluded:", missing_delay)
print("Invalid delay records:", malformed)
print("Clean records:", kept)
print("Delayed flights:", delayed)
print("Early departures:", early)
print("Output:", output_file)
