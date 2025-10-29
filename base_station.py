from virtual_sensors import generate_sensor_data
from network_simulation import simulate_5g_transmission
import pandas as pd
import time

def base_station_receiver():
    print("📡 Base Station Active...\n")
    collected_data = []

    for _ in range(10):  # runs 10 rounds
        sensor_data = generate_sensor_data()
        for packet in sensor_data:
            transmitted = simulate_5g_transmission(packet)
            if transmitted:
                print("✅ Received:", transmitted)
                collected_data.append(transmitted)
        time.sleep(3)

    # Save collected data
    df = pd.DataFrame(collected_data)
    df.to_csv("traffic_data.csv", index=False)
    print("\n💾 Data saved to traffic_data.csv successfully!")

if __name__ == "__main__":
    base_station_receiver()

