from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    'test_dag',
    start_date=datetime(2025, 9, 3),
    schedule_interval=None,  # run only when triggered manually
    catchup=False,
) as dag:

    task1 = BashOperator(
        task_id='print_hello',
        bash_command='echo "Hello Airflow! Test successful."'
    )
