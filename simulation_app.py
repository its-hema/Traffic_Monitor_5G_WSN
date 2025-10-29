import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime
import plotly.express as px
from traffic_prediction import predict_future_traffic

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(page_title="5G Enabled WSN - Bangalore", layout="wide")
st.title("🚦 5G Enabled WSN Simulation & Traffic Prediction – Bangalore")
st.markdown("""
This dashboard simulates real-time **5G Wireless Sensor Network (WSN)** traffic data in Bangalore  
and predicts **future traffic conditions** using **Machine Learning**.
""")

# -----------------------------
# INITIALIZATION
# -----------------------------
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=[
        "Sensor ID", "Location", "Vehicle Count", "Avg Speed", "5G Latency (ms)", "Timestamp"
    ])

# Bangalore locations
locations = [
    ("MG Road", 12.975, 77.605),
    ("Silk Board", 12.917, 77.623),
    ("Whitefield", 12.969, 77.749),
    ("Electronic City", 12.839, 77.677),
    ("Hebbal", 13.035, 77.589),
    ("Koramangala", 12.935, 77.615)
]

# -----------------------------
# FUNCTION: GENERATE LIVE SENSOR DATA
# -----------------------------


def generate_sensor_data():
    data = []
    for i, (loc, lat, lon) in enumerate(locations, 1):
        data.append({
            "Sensor ID": f"S{i}",
            "Location": loc,
            "Latitude": lat,
            "Longitude": lon,
            "Vehicle Count": random.randint(20, 150),
            "Avg Speed": round(random.uniform(20, 80), 2),
            "5G Latency (ms)": round(random.uniform(1, 10), 2),
            "Timestamp": datetime.now().strftime("%H:%M:%S")
        })
    return data


# -----------------------------
# SECTION 1: REAL-TIME SIMULATION
# -----------------------------
st.header("📡 Real-Time 5G WSN Data Simulation")

run = st.checkbox("▶️ Run Simulation")
placeholder = st.empty()

if run:
    st.success("Simulation running... (press Stop to pause)")
    for _ in range(15):
        new_data = pd.DataFrame(generate_sensor_data())
        st.session_state.data = pd.concat(
            [st.session_state.data, new_data], ignore_index=True)

        with placeholder.container():
            col1, col2 = st.columns(2)

            # 5G Latency Bar Chart
            with col1:
                st.subheader("📶 5G Latency by Location")
                fig1 = px.bar(
                    new_data, x="Location", y="5G Latency (ms)",
                    color="Location", title="Real-Time 5G Latency"
                )
                st.plotly_chart(fig1, use_container_width=True)

            # Average Speed Line Chart
            with col2:
                st.subheader("🚗 Average Speed by Location")
                fig2 = px.line(
                    new_data, x="Location", y="Avg Speed",
                    markers=True, title="Real-Time Vehicle Speed"
                )
                st.plotly_chart(fig2, use_container_width=True)

            # Display Latest Data
            st.dataframe(new_data, use_container_width=True)
        time.sleep(2)

else:
    st.warning("Simulation paused. Check the box above to start.")

# -----------------------------
# SECTION 2: FUTURE TRAFFIC PREDICTION
# -----------------------------
st.markdown("---")
st.header("📈 Future Traffic Prediction (Bangalore)")

# Sidebar Inputs
st.sidebar.header("🕒 Select Prediction Parameters")
date = st.sidebar.date_input("Select Date")
time_input = st.sidebar.time_input("Select Time")

if st.sidebar.button("🔮 Predict Future Traffic"):
    try:
        preds = predict_future_traffic(
            "bangalore_synthetic.csv", date, time_input)

        # Categorize Traffic Levels
        def traffic_level(v):
            if v > 100:
                return "High"
            elif v > 60:
                return "Moderate"
            else:
                return "Low"

        preds["Traffic Level"] = preds["predicted_vehicle_count"].apply(
            traffic_level)
        color_map = {"Low": "green", "Moderate": "orange", "High": "red"}

        st.subheader(
            f"🗓️ Predicted Traffic Conditions for {date} {time_input}")
        st.dataframe(preds, use_container_width=True)

        # Visualize on Map
        st.subheader("🗺️ Bangalore Traffic Prediction Map")
        fig = px.scatter_mapbox(
            preds,
            lat="latitude",
            lon="longitude",
            color="Traffic Level",
            size="predicted_vehicle_count",
            hover_name="location",
            color_discrete_map=color_map,
            zoom=11,
            mapbox_style="carto-positron"
        )
        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"Prediction failed: {e}")
else:
    st.info("Please select a date and time on the left sidebar to predict future traffic conditions.")
