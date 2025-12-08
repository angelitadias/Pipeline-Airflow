from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# --- CONFIGURAÇÃO PARA DOCKER ---
sys.path.append('/opt/airflow')
# --------------------------------

# --- IMPORTS CORRIGIDOS (Baseado nos seus arquivos reais) ---
# O arquivo é extract.py
from src.extract import extract_data

# O arquivo é bronze_to_silver.py (CORRIGIDO AQUI)
from src.bronze_to_silver import process_silver

# O arquivo é silver_to_gold.py (CORRIGIDO AQUI)
from src.silver_to_gold import process_gold

default_args = {
    'owner': 'engenheiro_dados',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'elt_gastos_deputados',
    default_args=default_args,
    description='Pipeline ELT completo: Bronze -> Silver -> Gold com DuckDB',
    schedule_interval=None, 
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['elt', 'duckdb', 'brasil_io'],
) as dag:

    t_extract = PythonOperator(
        task_id='extract_to_bronze',
        python_callable=extract_data
    )

    t_silver = PythonOperator(
        task_id='bronze_to_silver',
        python_callable=process_silver
    )

    t_gold = PythonOperator(
        task_id='silver_to_gold',
        python_callable=process_gold
    )

    t_extract >> t_silver >> t_gold