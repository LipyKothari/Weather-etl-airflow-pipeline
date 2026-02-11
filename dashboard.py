import streamlit as st
import psycopg2
import pandas as pd

st.title("Weather Data Dashboard")

# Load data from PostgreSQL
def load_data():
    conn = psycopg2.connect(
        host="127.0.0.1",
        database="airflow",
        user="airflow",
        password="airflow",
        port="5432"
    )

    query = "SELECT * FROM weather_data ORDER BY timestamp ASC"
    df = pd.read_sql(query, conn)

    conn.close()

    # Convert timestamp to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    return df

df = load_data()

# Show raw data
st.subheader("Weather Data Table")
st.dataframe(df)

# Set timestamp as index for charts
df_chart = df.set_index("timestamp")

# Temperature trend
st.subheader("Temperature Trend")
st.line_chart(df_chart["temperature"])

# Humidity trend
st.subheader("Humidity Trend")
st.line_chart(df_chart["humidity"])

# Wind speed trend
st.subheader("Wind Speed Trend")
st.line_chart(df_chart["wind_speed"])
