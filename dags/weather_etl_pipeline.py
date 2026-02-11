from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import requests
import psycopg2

# PostgreSQL connection details
DB_NAME = "airflow"
DB_USER = "airflow"
DB_PASSWORD = "airflow"
DB_HOST = "postgres"
DB_PORT = "5432"

# Mumbai coordinates
API_URL = "https://api.open-meteo.com/v1/forecast?latitude=19.0760&longitude=72.8777&current_weather=true&hourly=relativehumidity_2m,windspeed_10m"

# Extract task
def extract_weather():
    response = requests.get(API_URL)
    data = response.json()

    weather = {
        "city": "Mumbai",
        "temperature": data["current_weather"]["temperature"],
        "wind_speed": data["current_weather"]["windspeed"],
        "timestamp": data["current_weather"]["time"],
        "humidity": data["hourly"]["relativehumidity_2m"][0]
    }

    print("Extracted:", weather)
    return weather


def transform_weather(ti):
    weather = ti.xcom_pull(task_ids="extract_task")

    from datetime import datetime

    # Convert ISO format to proper PostgreSQL timestamp
    timestamp = datetime.fromisoformat(weather["timestamp"])

    transformed = {
        "city": weather["city"],
        "temperature": float(weather["temperature"]),
        "wind_speed": float(weather["wind_speed"]),
        "humidity": float(weather["humidity"]),
        "timestamp": timestamp
    }

    print("Transformed:", transformed)
    return transformed


# Load task
def load_weather(ti):
    weather = ti.xcom_pull(task_ids="transform_task")

    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )

    cursor = conn.cursor()

    # Create improved table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_data (
            id SERIAL PRIMARY KEY,
            city VARCHAR(50),
            temperature FLOAT,
            humidity FLOAT,
            wind_speed FLOAT,
            timestamp TIMESTAMP
        );
    """)

    cursor.execute("""
        INSERT INTO weather_data (city, temperature, humidity, wind_speed, timestamp)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        weather["city"],
        weather["temperature"],
        weather["humidity"],
        weather["wind_speed"],
        weather["timestamp"]
    ))

    conn.commit()
    cursor.close()
    conn.close()

    print("Loaded into database")


# DAG definition
default_args = {
    "owner": "airflow",
    "retries": 2,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="weather_etl_pipeline",
    default_args=default_args,
    description="Advanced Weather ETL Pipeline",
    schedule_interval="@hourly",
    start_date=datetime(2024, 1, 1),
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract_task",
        python_callable=extract_weather
    )

    transform_task = PythonOperator(
        task_id="transform_task",
        python_callable=transform_weather
    )

    load_task = PythonOperator(
        task_id="load_task",
        python_callable=load_weather
    )

    extract_task >> transform_task >> load_task
