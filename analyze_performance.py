import pandas as pd

# Load the dataset
df = pd.read_csv("traffic_data.csv")
print("📊 Data loaded for analysis.\n")

# 1️⃣ Average latency and speed
avg_latency = df["5G_latency_ms"].mean()
avg_speed = df["avg_speed"].mean()

# 2️⃣ Total vehicle count
total_vehicles = df["vehicle_count"].sum()

# 3️⃣ Most congested area (max vehicle_count)
most_congested = df.loc[df["vehicle_count"].idxmax()]["location"]

# 4️⃣ Fastest road (max avg_speed)
fastest_road = df.loc[df["avg_speed"].idxmax()]["location"]

print("📈 --- PERFORMANCE ANALYSIS ---")
print(f"⚡ Average 5G Latency: {avg_latency:.2f} ms")
print(f"🚗 Average Vehicle Speed: {avg_speed:.2f} km/h")
print(f"🚦 Total Vehicles Counted: {total_vehicles}")
print(f"🏙️ Most Congested Area: {most_congested}")
print(f"🛣️ Fastest Road: {fastest_road}")
print("\n✅ Analysis complete.")
