import time

from python_simulation.sensor_simulator import SensorSimulator
from python_simulation.irrigation_controller import IrrigationController
from python_simulation.alerts import AlertManager
from python_simulation.logger import initialize_csv
from python_simulation.logger import log_data

sensor = SensorSimulator()
controller = IrrigationController()
alert_manager = AlertManager()

initialize_csv()

TOTAL_READINGS = 100
INTERVAL_SECONDS = 5

print("SMART AGRICULTURE SYSTEM STARTED")
print(f"Generating {TOTAL_READINGS} sensor readings...\n")

for reading_no in range(1, TOTAL_READINGS + 1):

    data = sensor.generate_data()

    pump_status = controller.check_pump_status(
        data["soil_moisture"]
    )

    alerts = alert_manager.generate_alerts(
        data["soil_moisture"],
        data["temperature"],
        data["water_level"]
    )

    data["pump_status"] = pump_status
    data["alerts"] = "; ".join(alerts)

    log_data(data)

    print("\n====================================")
    print(f"Reading {reading_no}/{TOTAL_READINGS}")
    print("====================================")

    print(
        f"Soil Moisture : {data['soil_moisture']}%"
    )

    print(
        f"Temperature   : {data['temperature']}°C"
    )

    print(
        f"Humidity      : {data['humidity']}%"
    )

    print(
        f"Light         : {data['light_intensity']} lux"
    )

    print(
        f"Water Level   : {data['water_level']}%"
    )

    print(
        f"Pump Status   : {pump_status}"
    )

    if alerts:
        print("\nALERTS:")
        for alert in alerts:
            print(f"-> {alert}")
    else:
        print("\nNo Alerts")

    if reading_no < TOTAL_READINGS:
        time.sleep(INTERVAL_SECONDS)

print("\n====================================")
print("SIMULATION COMPLETED SUCCESSFULLY")
print(f"Total Readings Generated: {TOTAL_READINGS}")
print("Data saved to: data/sensor_data.csv")
print("====================================")