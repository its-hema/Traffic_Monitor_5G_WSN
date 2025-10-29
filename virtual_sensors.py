import random, time, json, datetime

# Define number of sensors
NUM_SENSORS = 5

# Create virtual sensor nodes
sensors = [
    {"id": f"S{i+1}", "location": loc}
    for i, loc in enumerate(["MG Road", "Anna Salai", "Velachery", "Guindy", "OMR"])
]

def generate_sensor_data():
    """Generate synthetic traffic data"""
    data = []
    for s in sensors:
        entry = {
            "sensor_id": s["id"],
            "location": s["location"],
            "vehicle_count": random.randint(10, 100),
            "avg_speed": round(random.uniform(30, 80), 2),
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        data.append(entry)
    return data

if __name__ == "__main__":
    while True:
        sensor_data = generate_sensor_data()
        print(json.dumps(sensor_data, indent=2))
        time.sleep(3)  # data generated every 3 seconds
