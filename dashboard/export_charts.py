import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/sensor_data.csv")

charts = {
    "soil_moisture": "Soil Moisture Trend",
    "temperature": "Temperature Trend",
    "humidity": "Humidity Trend",
    "water_level": "Water Level Trend"
}

for column, title in charts.items():

    plt.figure(figsize=(8,4))

    plt.plot(df[column])

    plt.title(title)

    plt.xlabel("Reading Number")

    plt.ylabel(column)

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        f"outputs/{column}_trend.png"
    )

    plt.close()

print("All charts saved successfully.")