import pandas as pd
import random
from datetime import datetime, timedelta

# Step 1: Load your base dataset
df = pd.read_csv("Banglore_traffic_Dataset.csv")

# Step 2: Define how many synthetic records you want
num_records = 200  # you can increase this number
start_time = datetime.now()

synthetic_data = []

# Step 3: Generate synthetic traffic readings
for i in range(num_records):
    record = {
        "sensor_id": f"S{random.randint(1,5)}",
        "location": random.choice(["MG Road", "Anna Salai", "Velachery", "Guindy", "OMR"]),
        "vehicle_count": int(random.uniform(20, 120)),
        "avg_speed": round(random.uniform(25, 80), 2),
        "timestamp": (start_time + timedelta(seconds=i*3)).strftime("%Y-%m-%d %H:%M:%S"),
        "5G_latency_ms": round(random.uniform(1, 10), 2)
    }
    synthetic_data.append(record)

# Step 4: Convert to DataFrame
synthetic_df = pd.DataFrame(synthetic_data)

# Step 5: Save to CSV for your project
synthetic_df.to_csv("traffic_data.csv", index=False)

print("✅ Synthetic dataset generated successfully: traffic_data.csv")
print(synthetic_df.head())
