from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def hello_task():
    print("Hello from Airflow!")

with DAG(dag_id='hello_dag', start_date=datetime(2024, 1, 1), schedule_interval='@daily'):
    task1 = PythonOperator(task_id='hello', python_callable=hello_task)