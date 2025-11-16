from datetime import datetime
from airflow.operators.empty import EmptyOperator
from airflow.models import DAG

with DAG(
    dag_id='primer_dag',
    description='Este es un DAG de ejemplo para Airflow',
    start_date=datetime(2025, 1, 1),
    schedule='@once',
    ) as dag:
    
    t1=EmptyOperator(task_id='dummy_task')

    t1