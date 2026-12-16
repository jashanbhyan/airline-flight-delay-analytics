from datetime import datetime

def get_date_features(date_string):
    flight_date = datetime.strptime(
        date_string, "%Y-%m-%d"
    ).date()

    return {
        "month": flight_date.month,
        "day": flight_date.day,
        "day_of_week": flight_date.weekday() + 1
    }

date_string = "2015-12-17"

features = get_date_features(date_string)

print("FLIGHT DATE:", date_string)
print("Month:", features["month"])
print("Day:", features["day"])
print("Day of week:", features["day_of_week"])