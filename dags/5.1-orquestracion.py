from datetime import datetime
from airflow.models import DAG
from airflow.operators.bash import BashOperator

def print_hello():
    print("Hello from PythonOperator!")

with DAG(
    dag_id='5.1-orquestracion',
    description='Probando la orquestracion',
    start_date=datetime(2022, 5, 1),
    end_date=datetime(2022, 6, 1),
    schedule='@daily',
    default_args={
        'depend_on_past': True,
        'max_active_runs': 1
        }
    ) as dag:
    
    t1 = BashOperator(task_id='bash_task1',
                      bash_command="sleep 2 && echo 'tarea 1'")
    
    t2 = BashOperator(task_id='bash_task2',
                      bash_command="sleep 2 && echo 'tarea 2'")
    
    t3 = BashOperator(task_id='bash_task3',
                    bash_command="sleep 2 && echo 'tarea 3'")
    
    t4 = BashOperator(task_id='bash_task4',
                    bash_command="sleep 2 && echo 'tarea 4'")
    
    t1 >> t2 >> [t3, t4]