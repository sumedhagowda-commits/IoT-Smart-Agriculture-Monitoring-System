import csv
import os
from datetime import datetime

CSV_FILE = "data/sensor_data.csv"

def initialize_csv():

    if not os.path.exists(CSV_FILE):

        with open(
                CSV_FILE,
                "w",
                newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "timestamp",
                "soil_moisture",
                "temperature",
                "humidity",
                "light_intensity",
                "water_level",
                "pump_status",
                "alerts"
            ])

def log_data(data):

    with open(
            CSV_FILE,
            "a",
            newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            data["soil_moisture"],
            data["temperature"],
            data["humidity"],
            data["light_intensity"],
            data["water_level"],
            data["pump_status"],
            data["alerts"]
        ])