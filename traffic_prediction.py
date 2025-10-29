import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from datetime import timedelta
import numpy as np


def predict_future_traffic(dataset_path, date_str, time_str):
    df = pd.read_csv(dataset_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Convert timestamp to numeric time feature
    df["time_numeric"] = df["timestamp"].astype(int) / 10**9

    # Train a RandomForest model per location
    predictions = []
    target_time = pd.to_datetime(f"{date_str} {time_str}")

    for loc in df["location"].unique():
        subset = df[df["location"] == loc]
        X = subset[["time_numeric"]]
        y = subset["vehicle_count"]

        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X, y)

        future_time_numeric = np.array(
            [(target_time.value / 10**9)]).reshape(-1, 1)
        pred_vehicle_count = model.predict(future_time_numeric)[0]

        predictions.append({
            "location": loc,
            "predicted_vehicle_count": int(pred_vehicle_count),
            "latitude": subset["latitude"].iloc[0],
            "longitude": subset["longitude"].iloc[0]
        })

    return pd.DataFrame(predictions)
