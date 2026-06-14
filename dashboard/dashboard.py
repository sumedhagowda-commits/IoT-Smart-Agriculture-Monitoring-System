import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Agriculture Dashboard",
    layout="wide"
)

st.title(
    "🌱 IoT Smart Agriculture Dashboard"
)

try:

    df = pd.read_csv(
        "data/sensor_data.csv"
    )

    st.subheader(
        "Latest Sensor Data"
    )

    st.dataframe(df.tail(10))

    latest = df.iloc[-1]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Soil Moisture",
        f"{latest['soil_moisture']}%"
    )

    c2.metric(
        "Temperature",
        f"{latest['temperature']} °C"
    )

    c3.metric(
        "Humidity",
        f"{latest['humidity']}%"
    )

    st.subheader(
        "Sensor Trends"
    )

    st.line_chart(
        df["soil_moisture"]
    )

    st.line_chart(
        df["temperature"]
    )

    st.line_chart(
        df["humidity"]
    )

    st.line_chart(
        df["water_level"]
    )

except Exception:

    st.warning(
        "Run main.py first to generate data."
    )