import pandas as pd
import random
from datetime import datetime, timedelta

# Define Bangalore traffic hotspots with coordinates
bangalore_locations = [
    ("MG Road", 12.975, 77.605),
    ("Silk Board", 12.917, 77.623),
    ("Whitefield", 12.969, 77.749),
    ("Electronic City", 12.839, 77.677),
    ("Hebbal", 13.035, 77.589),
    ("Koramangala", 12.935, 77.615)
]

data = []
start_time = datetime.now() - timedelta(days=2)

for i in range(500):
    loc, lat, lon = random.choice(bangalore_locations)
    record = {
        "location": loc,
        "latitude": lat,
        "longitude": lon,
        "vehicle_count": random.randint(20, 150),
        "avg_speed": round(random.uniform(20, 80), 2),
        "timestamp": (start_time + timedelta(minutes=i*10)).strftime("%Y-%m-%d %H:%M:%S")
    }
    data.append(record)

df = pd.DataFrame(data)
df.to_csv("bangalore_synthetic.csv", index=False)
print("✅ Bangalore synthetic dataset generated successfully.")
print(df.head())
