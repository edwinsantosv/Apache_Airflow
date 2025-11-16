from datetime import datetime
from airflow.operators.python import PythonOperator
from airflow.models import DAG

def print_hello():
    print("Hello from PythonOperator!")

with DAG(
    dag_id='pythonoperator',
    description='Primer DAG usando PythonOperator',
    start_date=datetime(2025, 1, 1),
    schedule='@once',
    ) as dag:
    
    t1=PythonOperator(task_id='hello_with_python_operator', 
                        python_callable=print_hello)
    
    t1