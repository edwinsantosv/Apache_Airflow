from datetime import datetime
from airflow import DAG
from hellooperator import HelloOperator


with DAG(
    dag_id='customoperator',
    description='Primer DAG usando customoperator',
    start_date=datetime(2025, 1, 1),
    schedule='@once',
    ) as dag:
    
    t1=HelloOperator(task_id='hello_with_custom_operator', 
                     name='Edwin')
    
    t1