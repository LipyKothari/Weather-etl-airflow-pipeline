Weather ETL Pipeline using Apache Airflow, PostgreSQL, and Streamlit

This project is an end-to-end ETL pipeline that collects weather data from an API, processes it, stores it in a PostgreSQL database, and displays it using a Streamlit dashboard. The pipeline is orchestrated using Apache Airflow and runs inside Docker containers.

The purpose of this project was to understand how real data pipelines are built and managed using industry tools such as Airflow, Docker, PostgreSQL, and Streamlit.

Overview

The pipeline consists of three main steps:

Extract  
Weather data is fetched from an external weather API.

Transform  
The data is cleaned and structured into a consistent format.

Load  
The processed data is stored in a PostgreSQL database.

The stored data is then visualized using a Streamlit dashboard, which shows the weather records and trends over time.

Tools and technologies used

Python  
Apache Airflow  
PostgreSQL  
Streamlit  
Docker  
Pandas  
psycopg2  

Project structure

airflow-etl-project/

dags/  
    weather_etl_pipeline.py  

dashboard.py  
docker-compose.yaml  
requirements.txt  
.env  

How to run the project

Start Docker containers

docker compose up -d

This starts Airflow, PostgreSQL, and Redis.

Airflow interface will be available at  
http://localhost:8080

Run the dashboard

Activate the virtual environment:

source .venv/bin/activate

Run Streamlit:

streamlit run dashboard.py

The dashboard will open at  
http://localhost:8501

What the dashboard shows

Weather data stored in the database  
Temperature trend  
Humidity trend  
Wind speed trend  

What this project demonstrates

Building an ETL pipeline from scratch  
Using Airflow for workflow orchestration  
Connecting Python to PostgreSQL  
Containerizing services using Docker  
Creating a simple data dashboard  

Future improvements

Support for multiple cities  
More frequent data collection  
Deployment on a cloud platform such as AWS  
Improved dashboard visualizations  

Author

Lipy Kothari  
https://github.com/LipyKothari
