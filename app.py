
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from datetime import date

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Airline Flight Analytics",
    page_icon="✈️",
    layout="wide"
)

DATA = Path("dashboard_data/ready")

# =====================================================
# LOAD ANALYTICS DATA
# =====================================================

@st.cache_data
def load_data():
    return {
        "airline": pd.read_csv(DATA / "airline.csv"),
        "airport": pd.read_csv(DATA / "airport.csv"),
        "route": pd.read_csv(DATA / "route.csv"),
        "monthly": pd.read_csv(DATA / "monthly.csv"),
        "weekly": pd.read_csv(DATA / "weekly.csv"),
        "departure": pd.read_csv(DATA / "departure_time.csv"),
        "comparison": pd.read_csv(DATA / "delay_comparison.csv")
    }

data = load_data()

airline = data["airline"]
airport = data["airport"]
route = data["route"]
monthly = data["monthly"]
weekly = data["weekly"]
departure = data["departure"]
comparison = data["comparison"]

# =====================================================
# HEADER
# =====================================================

st.markdown("""<style>
.stApp{background:#f3f6fb}
[data-testid="stSidebar"]{background:#fff;border-right:1px solid #dde4ef}
[data-testid="stMetric"],[class*="st-key-card"]{background:#fff;border:1px solid #dde4ef;border-radius:14px;padding:18px}
</style>""", unsafe_allow_html=True)

st.title("✈️ FlightIQ")
st.caption("US domestic flights, 2015 · Hive-powered analytics · Machine Learning prediction")

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Overview",
        "Airline Analytics",
        "Airport & Route Analytics",
        "Time-Based Analytics",
        "Flight Prediction",
        "Model Performance"
    ]
)

# =====================================================
# OVERVIEW
# =====================================================

if page == "Overview":

    st.header("Flight Operations Overview")

    total_flights = int(airline["total_flights"].sum())
    delayed_flights = int(airline["delayed_flights"].sum())
    on_time_flights = int(airline["on_time_flights"].sum())

    delay_rate = delayed_flights / total_flights * 100

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Flights", f"{total_flights:,}")
    c2.metric("Delayed Flights", f"{delayed_flights:,}")
    c3.metric("On-Time / Early", f"{on_time_flights:,}")
    c4.metric("Delay Rate", f"{delay_rate:.2f}%")

    def show(key, title, fig, height=300):
        fig.update_layout(height=height, margin=dict(l=0, r=0, t=10, b=0),
                          paper_bgcolor="#fff", plot_bgcolor="#fff",
                          font_color="#16213a", xaxis_title=None, yaxis_title=None)
        with st.container(key=f"card_{key}"):
            st.subheader(title)
            st.plotly_chart(fig, width="stretch", theme=None)

    def rate_bars(df, x):
        peak = df["delay_percentage"].max()
        fig = px.bar(df, x=x, y="delay_percentage", text_auto=".0f")
        fig.update_traces(marker_color=["#b45309" if v == peak else "#0369a1"
                                        for v in df["delay_percentage"]])
        return fig

    left, right = st.columns([2, 1])
    with left:
        show("month", "Delay rate by month (%)", rate_bars(monthly, "month_name"))
    with right:
        status = comparison.assign(
            label="Dep: " + comparison["departure_status"].str.split().str[0]
            + " / Arr: " + comparison["arrival_status"].str.split().str[0])
        fig = px.pie(status, names="label", values="flight_count", hole=0.6,
                     color_discrete_sequence=["#b45309", "#b91c1c", "#0369a1", "#047857"])
        fig.update_layout(legend=dict(orientation="h"))
        show("status", "Departure vs arrival", fig)

    left, right = st.columns(2)
    with left:
        show("hour", "Delay rate by departure hour (%)", rate_bars(departure, "time_label"), 420)
    with right:
        ranked = airline.sort_values("delay_percentage")
        fig = px.bar(ranked, x="delay_percentage", y="airline", orientation="h", text_auto=".1f")
        fig.update_traces(marker_color="#0369a1")
        show("airline", "Airlines by delay rate (%)", fig, 420)

    show("week", "Delay rate by weekday (%)", rate_bars(weekly, "day_name"), 260)

# =====================================================
# AIRLINE ANALYTICS
# =====================================================

elif page == "Airline Analytics":

    st.header("Airline Performance")

    airline_sorted = airline.sort_values(
        "delay_percentage",
        ascending=False
    )

    fig = px.bar(
        airline_sorted,
        x="airline",
        y="delay_percentage",
        color="delay_percentage",
        labels={
            "airline": "Airline",
            "delay_percentage": "Delay (%)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Airline Statistics")

    st.dataframe(
        airline_sorted,
        width="stretch",
        hide_index=True
    )

# =====================================================
# AIRPORT AND ROUTE ANALYTICS
# =====================================================

elif page == "Airport & Route Analytics":

    st.header("Airport Performance")

    top_airports = airport.sort_values(
        "total_flights",
        ascending=False
    ).head(15)

    fig = px.bar(
        top_airports,
        x="airport_name",
        y="total_flights",
        color="delay_percentage",
        labels={
            "airport_name": "Airport",
            "total_flights": "Total Flights",
            "delay_percentage": "Delay (%)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    st.divider()

    st.header("Route Performance")

    top_routes = route.sort_values(
        "delay_percentage",
        ascending=False
    ).head(15)

    top_routes["route_name"] = (
        top_routes["origin_code"] + " → " +
        top_routes["destination_code"]
    )

    fig = px.bar(
        top_routes,
        x="route_name",
        y="delay_percentage",
        color="delay_percentage",
        labels={
            "route_name": "Route",
            "delay_percentage": "Delay (%)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Route Statistics")

    st.dataframe(
        top_routes,
        width="stretch",
        hide_index=True
    )

# =====================================================
# TIME-BASED ANALYTICS
# =====================================================

elif page == "Time-Based Analytics":

    st.header("Time-Based Delay Analysis")

    st.subheader("Scheduled Departure Hour")

    fig = px.line(
        departure,
        x="time_label",
        y="delay_percentage",
        markers=True,
        labels={
            "time_label": "Departure Hour",
            "delay_percentage": "Delay (%)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Monthly Flight Volume")

    fig = px.bar(
        monthly,
        x="month_name",
        y="total_flights"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Weekly Flight Volume")

    fig = px.bar(
        weekly,
        x="day_name",
        y="total_flights"
    )

    st.plotly_chart(fig, width="stretch")

# =====================================================
# FLIGHT PREDICTION
# =====================================================

elif page == "Flight Prediction":

    from prediction_engine import predict_flight

    st.header("Flight Delay Prediction")

    st.write(
        "Enter flight details to estimate departure delay probability."
    )

    @st.cache_data
    def load_airports():

        df = pd.read_csv("dataset/raw/airports.csv")

        df = df.dropna(subset=["IATA_CODE"])

        df["IATA_CODE"] = (
            df["IATA_CODE"].astype(str).str.strip()
        )

        return df[df["IATA_CODE"].str.len() == 3]

    airports = load_airports()

    airport_codes = sorted(
        airports["IATA_CODE"].unique()
    )

    airport_labels = {
        row["IATA_CODE"]: (
            f'{row["IATA_CODE"]} - {row["CITY"]}'
        )
        for _, row in airports.iterrows()
    }

    airline_codes = [
        "AA", "AS", "B6", "DL", "EV", "F9", "HA",
        "MQ", "NK", "OO", "UA", "US", "VX", "WN"
    ]

    st.divider()

    with st.form("flight_prediction_form"):

        st.subheader("Flight Information")

        c1, c2 = st.columns(2)

        with c1:

            selected_airline = st.selectbox(
                "Airline",
                airline_codes
            )

            origin = st.selectbox(
                "Origin Airport",
                airport_codes,
                format_func=lambda x: airport_labels.get(x, x)
            )

            departure_time = st.time_input(
                "Scheduled Departure Time"
            )

        with c2:

            destination_options = [
                code for code in airport_codes
                if code != origin
            ]

            destination = st.selectbox(
                "Destination Airport",
                destination_options,
                format_func=lambda x: airport_labels.get(x, x)
            )

            arrival_time = st.time_input(
                "Scheduled Arrival Time"
            )

            flight_date = st.date_input(
                "Flight Date",
                value=date.today()
            )

        distance = st.number_input(
            "Flight Distance (miles)",
            min_value=1.0,
            max_value=10000.0,
            value=1000.0,
            step=50.0
        )

        submitted = st.form_submit_button(
            "Predict Flight Delay",
            type="primary",
            width="stretch"
        )

    if submitted:

        try:

            result = predict_flight(
                airline=selected_airline,
                origin=origin,
                destination=destination,
                flight_date=flight_date.strftime("%Y-%m-%d"),
                departure_time=departure_time.strftime("%H:%M"),
                arrival_time=arrival_time.strftime("%H:%M"),
                distance=distance
            )

            st.divider()

            st.subheader("Prediction Result")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Delay Probability",
                f'{result["delay_probability"]:.2f}%'
            )

            c2.metric(
                "Model Threshold",
                f'{result["threshold"]:.2f}%'
            )

            c3.metric(
                "Flight Route",
                result["route"]
            )

            probability = result["delay_probability"]

            st.progress(
                min(max(probability / 100, 0.0), 1.0),
                text=f"Estimated delay probability: {probability:.2f}%"
            )

            if result["prediction"] == "Delayed":

                st.error(
                    "Prediction: FLIGHT LIKELY TO BE DELAYED"
                )

            else:

                st.success(
                    "Prediction: FLIGHT LIKELY TO BE ON TIME"
                )

            st.subheader("Flight Details")

            st.json(result)

            st.caption(
                "Model trained on historical 2015 data. "
                "Predictions for future dates are not validated "
                "and are not guarantees of actual flight outcomes."
            )

        except Exception as e:

            st.error(f"Prediction failed: {e}")

# =====================================================
# MODEL PERFORMANCE
# =====================================================

elif page == "Model Performance":

    st.header("Machine Learning Model Performance")

    st.caption(
        "Selected model: SGD Classifier | "
        "Test dataset: November–December 2015"
    )

    # PERFORMANCE METRICS

    c1, c2, c3 = st.columns(3)

    c1.metric("Accuracy", "42.84%")
    c2.metric("Precision", "20.92%")
    c3.metric("Recall", "83.11%")

    c4, c5, c6 = st.columns(3)

    c4.metric("F1 Score", "33.42%")
    c5.metric("ROC-AUC", "0.6401")
    c6.metric("PR-AUC", "0.2542")

    st.divider()

    # CONFUSION MATRIX

    st.subheader("Confusion Matrix")

    confusion = pd.DataFrame(
        [
            [266337, 506907],
            [27235, 134061]
        ],
        index=[
            "Actual On-Time",
            "Actual Delayed"
        ],
        columns=[
            "Predicted On-Time",
            "Predicted Delayed"
        ]
    )

    fig = px.imshow(
        confusion,
        text_auto=True,
        color_continuous_scale="Blues",
        labels={
            "x": "Predicted",
            "y": "Actual",
            "color": "Flight Count"
        }
    )

    st.plotly_chart(fig, width="stretch")

    st.divider()

    # MODEL COMPARISON

    st.subheader("SGD vs Random Forest")

    comparison_models = pd.DataFrame({

        "Model": [
            "SGD Classifier",
            "Random Forest"
        ],

        "Accuracy": [
            0.4284,
            0.6470
        ],

        "Precision": [
            0.2092,
            0.2446
        ],

        "Recall": [
            0.8311,
            0.5005
        ],

        "F1 Score": [
            0.3342,
            0.3286
        ],

        "ROC-AUC": [
            0.6401,
            0.6319
        ],

        "PR-AUC": [
            0.2542,
            0.2443
        ]
    })

    st.dataframe(
        comparison_models,
        width="stretch",
        hide_index=True
    )

    # RECALL COMPARISON

    st.subheader("Model Recall Comparison")

    recall_data = pd.DataFrame({
        "Model": [
            "SGD Classifier",
            "Random Forest"
        ],
        "Recall": [
            83.11,
            50.05
        ]
    })

    fig = px.bar(
        recall_data,
        x="Model",
        y="Recall",
        color="Model",
        text="Recall",
        labels={
            "Recall": "Recall (%)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    st.info(
        "SGD was selected because it detects a larger proportion "
        "of delayed flights and has slightly better F1, ROC-AUC "
        "and PR-AUC in this comparison. Its lower precision means "
        "it also generates more false alarms."
    )

    st.caption(
        "Evaluation uses the historical November–December 2015 "
        "test dataset. Future performance has not been validated."
    )

