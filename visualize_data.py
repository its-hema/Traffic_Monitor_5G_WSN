import pandas as pd
import matplotlib.pyplot as plt

# Load the collected data
df = pd.read_csv("traffic_data.csv")

print("📊 Dataset loaded successfully!")
print(df.head())

# Calculate analytics
avg_speed = df.groupby("location")["avg_speed"].mean()
avg_latency = df.groupby("location")["5G_latency_ms"].mean()
total_vehicles = df.groupby("location")["vehicle_count"].sum()

# --- Plot 1: Average Speed ---
plt.figure()
avg_speed.plot(kind="bar", color="skyblue", title="Average Vehicle Speed per Location (km/h)")
plt.ylabel("Speed (km/h)")
plt.xlabel("Location")
plt.tight_layout()
plt.show()

# --- Plot 2: Average Latency ---
plt.figure()
avg_latency.plot(kind="bar", color="orange", title="Average 5G Latency per Location (ms)")
plt.ylabel("Latency (ms)")
plt.xlabel("Location")
plt.tight_layout()
plt.show()

# --- Plot 3: Total Vehicles Detected ---
plt.figure()
total_vehicles.plot(kind="bar", color="green", title="Total Vehicles Detected per Location")
plt.ylabel("Vehicle Count")
plt.xlabel("Location")
plt.tight_layout()
plt.show()
