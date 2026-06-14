# 🌱 IoT-Enabled Smart Agriculture Monitoring System

## 📌 Project Overview

The IoT-Enabled Smart Agriculture Monitoring System is a smart farming solution designed to monitor environmental and soil conditions using IoT concepts. The system collects sensor data, analyzes field conditions, generates alerts, controls irrigation decisions, logs readings, and visualizes trends through a dashboard.

This project is implemented using Python-based simulation, making it suitable for students who do not have access to physical IoT hardware.

---

## 🎯 Problem Statement

Traditional farming often relies on manual monitoring of soil and environmental conditions, leading to:

* Water wastage
* Delayed irrigation decisions
* Reduced crop productivity
* Increased labor effort
* Lack of real-time monitoring

This project addresses these challenges by automating monitoring and irrigation decision-making using simulated IoT sensors.

---

## 🚀 Features

* Soil Moisture Monitoring
* Temperature Monitoring
* Humidity Monitoring
* Light Intensity Monitoring
* Water Level Monitoring
* Automatic Irrigation Decision Logic
* Low Soil Moisture Alerts
* High Temperature Alerts
* Low Water Level Alerts
* CSV Data Logging
* Interactive Streamlit Dashboard
* Sensor Trend Visualization
* Export Sensor Trend Charts as PNG Images
* Hardware-Free IoT Simulation

---

## 🛠 Technologies Used

### Programming

* Python 3

### Libraries

* Pandas
* Streamlit
* NumPy
* Matplotlib

### IoT Concepts

* Sensor Data Acquisition
* Threshold-Based Automation
* Alert Generation
* Data Logging
* Dashboard Visualization

### Simulation

* Virtual Sensor Data Generation

---

## 📂 Project Structure

```text
IoT-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/
│   └── smart_agriculture.ino
│
├── python_simulation/
│   ├── sensor_simulator.py
│   ├── irrigation_controller.py
│   ├── alerts.py
│   └── logger.py
│
├── dashboard/
│   ├── dashboard.py
│   └── export_charts.py
│
├── data/
│   └── sensor_data.csv
│
├── outputs/
│   ├── soil_moisture_trend.png
│   ├── temperature_trend.png
│   ├── humidity_trend.png
│   └── water_level_trend.png
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ System Workflow

```text
Virtual Sensors
       ↓
Sensor Data Generation
       ↓
Threshold Checking
       ↓
Alert Generation
       ↓
Pump Decision Logic
       ↓
CSV Data Logging
       ↓
Dashboard Visualization
       ↓
Chart Export
```

---

## 🌾 Monitored Parameters

| Parameter       | Purpose                            |
| --------------- | ---------------------------------- |
| Soil Moisture   | Determines irrigation requirements |
| Temperature     | Detects heat stress conditions     |
| Humidity        | Monitors environmental moisture    |
| Light Intensity | Measures available sunlight        |
| Water Level     | Monitors water availability        |

---

## 🚨 Alert Conditions

### Low Soil Moisture

```text
Soil Moisture < 30%
```

### High Temperature

```text
Temperature > 38°C
```

### Low Water Level

```text
Water Level < 20%
```

---

## 🔄 Irrigation Logic

```text
IF Soil Moisture < 30%
    Pump = ON
ELSE
    Pump = OFF
```

---

## 📦 Installation

### Clone Repository

```bash
git clone <repository-url>
cd IoT-Smart-Agriculture-Monitoring-System
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Step 1: Generate Sensor Data

```bash
python main.py
```

The system generates simulated sensor readings and stores them in:

```text
data/sensor_data.csv
```

---

### Step 2: Launch Dashboard

```bash
streamlit run dashboard/dashboard.py
```

Open:

```text
http://localhost:8501
```

---

### Step 3: Export Trend Charts

```bash
python dashboard/export_charts.py
```

Generated charts are saved in:

```text
outputs/
```

---

## 📊 Sample Console Output

```text
Reading 25/100

Soil Moisture : 22%
Temperature   : 41°C
Humidity      : 75%
Light         : 800 lux
Water Level   : 18%

Pump Status   : ON

ALERTS:
-> LOW SOIL MOISTURE
-> HIGH TEMPERATURE
-> LOW WATER LEVEL
```

---

## 📈 Dashboard Features

* Live Sensor Data Table
* Soil Moisture Trend Chart
* Temperature Trend Chart
* Humidity Trend Chart
* Water Level Trend Chart

---

## 🎓 Learning Outcomes

Through this project, I learned:

* IoT System Architecture
* Sensor Data Simulation
* Data Logging Techniques
* Alert Generation Logic
* Automated Irrigation Concepts
* Dashboard Development
* Python-Based IoT Applications
* Data Visualization
* GitHub Project Documentation

---

## 🔮 Future Enhancements

* ESP32 Hardware Integration
* MQTT Communication
* ThingSpeak Cloud Integration
* Blynk Mobile Dashboard
* Weather API Integration
* Machine Learning-Based Irrigation Prediction
* Mobile Notifications

---

## 👨‍💻 Author

Sumedha N

Student IoT Project – Smart Agriculture Monitoring System

Built for learning IoT, Embedded Systems, Automation, Smart Farming, and Data Analytics concepts.
