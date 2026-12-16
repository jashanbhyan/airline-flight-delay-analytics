
import pandas as pd

origin = pd.read_csv("dataset/ml/lookups/origin_rates.csv")
destination = pd.read_csv("dataset/ml/lookups/destination_rates.csv")
routes = pd.read_csv("dataset/ml/lookups/route_rates.csv")

print("AIRPORT LOOKUP CHECK")

for code in ["LAS", "MSP", "LAX", "SFO", "ATL"]:
    o = origin[origin["origin_airport"].astype(str) == code]
    d = destination[
        destination["destination_airport"].astype(str) == code
    ]

    print(f"\n{code}")
    print("Origin match:", o.to_dict("records"))
    print("Destination match:", d.to_dict("records"))

print("\nROUTE LOOKUP CHECK")

for route in ["LAS_MSP", "LAX_MIA", "SFO_ORD"]:
    match = routes[routes["route"].astype(str) == route]
    print(route, ":", match.to_dict("records"))

print("\nIDENTIFIER FORMAT COUNTS")

print(
    "Origin IATA entries:",
    origin["origin_airport"].astype(str).str.fullmatch(
        r"[A-Z]{3}"
    ).sum()
)

print(
    "Origin numeric entries:",
    origin["origin_airport"].astype(str).str.fullmatch(
        r"\d+"
    ).sum()
)

print(
    "Route IATA entries:",
    routes["route"].astype(str).str.fullmatch(
        r"[A-Z]{3}_[A-Z]{3}"
    ).sum()
)

print(
    "Route numeric entries:",
    routes["route"].astype(str).str.fullmatch(
        r"\d+_\d+"
    ).sum()
)
