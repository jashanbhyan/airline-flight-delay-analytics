
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# FOLDERS
# --------------------------------------------------

SOURCE = Path("dashboard_data")
OUTPUT = SOURCE / "ready"

OUTPUT.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 1. AIRLINE ANALYTICS
# --------------------------------------------------

airline = pd.read_csv(
    SOURCE / "airline.txt",
    header=None,
    names=[
        "airline",
        "total_flights",
        "delayed_flights",
        "on_time_flights",
        "delay_percentage"
    ],
    encoding="utf-8"
)

airline.to_csv(OUTPUT / "airline.csv", index=False)


# --------------------------------------------------
# 2. AIRPORT ANALYTICS
# --------------------------------------------------

airport = pd.read_csv(
    SOURCE / "airport.txt",
    header=None,
    names=[
        "airport_name",
        "city",
        "state",
        "total_flights",
        "delayed_flights",
        "on_time_flights",
        "delay_percentage"
    ],
    encoding="utf-8"
)

airport.to_csv(OUTPUT / "airport.csv", index=False)


# --------------------------------------------------
# 3. ROUTE ANALYTICS
# --------------------------------------------------

route = pd.read_csv(
    SOURCE / "route.txt",
    header=None,
    names=[
        "origin_code",
        "origin_city",
        "destination_code",
        "destination_city",
        "total_flights",
        "delayed_flights",
        "on_time_flights",
        "delay_percentage"
    ],
    encoding="utf-8"
)

route.to_csv(OUTPUT / "route.csv", index=False)


# --------------------------------------------------
# 4. MONTHLY ANALYTICS
# --------------------------------------------------

month = pd.read_csv(
    SOURCE / "monthly.txt",
    header=None,
    names=[
        "month",
        "total_flights",
        "delayed_flights",
        "delay_percentage"
    ]
)

month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

month["month_name"] = month["month"].map(month_names)

month = month.sort_values("month")

month.to_csv(OUTPUT / "monthly.csv", index=False)


# --------------------------------------------------
# 5. WEEKLY ANALYTICS
# --------------------------------------------------

weekly = pd.read_csv(
    SOURCE / "weekly.txt",
    header=None,
    names=[
        "day_number",
        "day_name",
        "total_flights",
        "delayed_flights",
        "delay_percentage"
    ]
)

weekly = weekly.sort_values("day_number")

weekly.to_csv(OUTPUT / "weekly.csv", index=False)


# --------------------------------------------------
# 6. DEPARTURE TIME ANALYTICS
# --------------------------------------------------

departure = pd.read_csv(
    SOURCE / "departure_time.txt",
    header=None,
    names=[
        "hour",
        "total_flights",
        "delayed_flights",
        "delay_percentage"
    ],
    dtype={"hour": str}
)

departure["hour"] = departure["hour"].astype(int)

departure = departure.sort_values("hour")

departure["time_label"] = departure["hour"].apply(
    lambda x: f"{x:02d}:00"
)

departure.to_csv(
    OUTPUT / "departure_time.csv",
    index=False
)


# --------------------------------------------------
# 7. DEPARTURE VS ARRIVAL ANALYTICS
# --------------------------------------------------

comparison = pd.read_csv(
    SOURCE / "delay_comparison.txt",
    header=None,
    names=[
        "departure_status",
        "arrival_status",
        "flight_count"
    ]
)

comparison.to_csv(
    OUTPUT / "delay_comparison.csv",
    index=False
)


# --------------------------------------------------
# VERIFY OUTPUT
# --------------------------------------------------

print("\nDASHBOARD DATA PREPARATION COMPLETE")

files = [
    "airline.csv",
    "airport.csv",
    "route.csv",
    "monthly.csv",
    "weekly.csv",
    "departure_time.csv",
    "delay_comparison.csv"
]

for filename in files:

    df = pd.read_csv(OUTPUT / filename)

    print(
        f"{filename:25} "
        f"Rows: {len(df):6} "
        f"Columns: {len(df.columns)}"
    )

print("\nOutput folder:", OUTPUT)
