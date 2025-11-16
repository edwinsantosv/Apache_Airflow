from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.providers.standard.sensors.filesystem import FileSensor


with DAG(
    dag_id="_Proyecto_Platzi_Satelite_DAG",
    description="Este proyecto se encarga de recopilar la data de la nasa y spaceX para enviarla al equipo de marketing de platzi",
    schedule="@daily",
    start_date=datetime(2025, 11, 14),
    max_active_runs=1,
    catchup=False,
) as dag:

    t1 = BashOperator(
        task_id="creating_file",
        bash_command="sleep 5 && echo 'OK' > /tmp/response_01012025.txt"
    )

    t1_check = BashOperator(
        task_id="confirm_file_created",
        bash_command="if test -f /tmp/response_01012025.txt; then echo 'File exists ✔'; else echo 'File NOT found ❌' && exit 1; fi"
    )

    t2 = FileSensor(
        task_id="waiting_file",
        fs_conn_id=None,
        filepath="/tmp/response_01012025.txt",
        poke_interval=10,
        timeout=600,
    )

    t3 = BashOperator(
        task_id="end_task",
        bash_command="echo 'El fichero ha llegado'"
    )

    t1 >> t1_check >> t2 >> t3
