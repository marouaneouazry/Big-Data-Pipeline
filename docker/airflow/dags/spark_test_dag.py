from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from datetime import datetime

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 9, 3),
}

with DAG('spark_hdfs_test',
         default_args=default_args,
         schedule_interval=None,
         catchup=False) as dag:

    spark_job = SparkSubmitOperator(
        task_id='bronze_to_parquet',
        application='/opt/airflow/spark-scripts/bronze_raw_to_parquet.py',  
        conn_id='spark_default',
        deploy_mode="client",
        verbose=True
    )
