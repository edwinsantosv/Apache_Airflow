from datetime import datetime
from airflow.operators.python import PythonOperator
from airflow.models import DAG
from airflow.operators.bash import BashOperator

def print_hello():
    print("Hello from PythonOperator!")

with DAG(
    dag_id='dependencias',
    description='Creando dependencias entre tareas',
    start_date=datetime(2025, 1, 1),
    schedule='@once',
    ) as dag:
    
    t1=PythonOperator(task_id='hello_with_python_operator', 
                        python_callable=print_hello)
    
    t2 = BashOperator(task_id='bash_task2',
                      bash_command="echo echo 'tarea 2'")
    
    t3 = BashOperator(task_id='bash_task3',
                    bash_command="echo echo 'tarea 3'")
    
    t4 = BashOperator(task_id='bash_task4',
                    bash_command="echo echo 'tarea 4'")
    
    t1 >> t2 >> [t3, t4]