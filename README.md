Weather Data ETL Pipeline using Apache Airflow, PostgreSQL, and Streamlit

This project implements a complete data pipeline that collects weather data from an external API, processes it, stores it in a PostgreSQL database, and visualizes it through a dashboard. The pipeline is orchestrated using Apache Airflow and runs in a fully containerized Docker environment.

This project was built to demonstrate practical data engineering concepts including ETL design, workflow orchestration, database integration, and real-time visualization.


1. Architecture overview

The pipeline follows a standard ETL workflow:

1. Extract  
   Weather data is fetched programmatically from a public weather API using Python.

2. Transform  
   The raw API response is parsed, cleaned, and converted into structured format using Pandas.

3. Load  
   The processed data is inserted into a PostgreSQL database table designed for time-series storage.

4. Orchestration  
   Apache Airflow schedules and manages the pipeline execution using DAGs.

5. Visualization  
   A Streamlit dashboard connects to PostgreSQL and displays live weather data and trends.


2. Tech stack and tools

This project uses industry-relevant tools commonly used in production data pipelines:

1. Apache Airflow  
   Workflow orchestration, scheduling, and monitoring.

2. PostgreSQL  
   Relational database for storing structured weather data.

3. Python  
   ETL logic, API integration, and database operations.

4. Streamlit  
   Interactive dashboard for data visualization.

5. Docker  
   Containerized environment for Airflow, PostgreSQL, and Redis.

6. Pandas  
   Data transformation and processing.

7. psycopg2  
   PostgreSQL database connectivity.


3. Pipeline workflow in detail

The Airflow DAG performs the following tasks:

1. extract_task  
   Fetches weather data from the API.

2. transform_task  
   Extracts and formats key fields including:
   - temperature  
   - humidity  
   - wind_speed  
   - timestamp  

3. load_task  
   Inserts the processed data into the PostgreSQL table weather_data.


4. Database schema

Table name: weather_data

Columns:

- id — primary key  
- city — city name  
- temperature — temperature in Celsius  
- humidity — humidity percentage  
- wind_speed — wind speed  
- timestamp — time of data collection  


5. Dashboard functionality

The Streamlit dashboard provides:

1. Tabular view of stored weather data  
2. Temperature trend visualization  
3. Humidity trend visualization  
4. Wind speed trend visualization  
5. Live connection to PostgreSQL database  


6. Project structure

airflow-etl-project/

- dags/
  - weather_etl_pipeline.py

- dashboard.py

- docker-compose.yaml

- requirements.txt

- .env


7. How to run locally

Step 1 — Start Airflow and PostgreSQL

docker compose up -d

Airflow UI will be available at:
http://localhost:8080


Step 2 — Run Streamlit dashboard

Activate virtual environment:

source .venv/bin/activate

Run dashboard:

streamlit run dashboard.py

Dashboard will be available at:
http://localhost:8501


8. Key skills demonstrated

This project demonstrates:

1. ETL pipeline development  
2. Apache Airflow DAG creation and scheduling  
3. PostgreSQL database integration  
4. API data ingestion  
5. Docker containerization  
6. Dashboard development with Streamlit  
7. End-to-end data pipeline architecture  


9. Future improvements

Planned enhancements include:

1. Multi-city weather tracking  
2. Cloud deployment (AWS or GCP)  
3. Data quality validation  
4. Advanced dashboard analytics  
5. Automated production scheduling  


Author

Lipy Kothari  
Engineering Student focused on Data Analytics, AI/ML, and Data Engineering  

GitHub:
https://github.com/LipyKothari
