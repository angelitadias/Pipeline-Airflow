from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# Adiciona a pasta raiz do projeto ao path do Python para conseguir importar o 'src'
# Ajuste este caminho se necessário conforme onde sua pasta 'src' está
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Importa as funções que criamos nos outros arquivos
from src.extract import extract_data
from src.transform_silver import process_silver
from src.transform_gold import process_gold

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
    schedule_interval=None, # Rodar manualmente (Trigger)
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['elt', 'duckdb', 'brasil_io'],
) as dag:

    # Tarefa 1: Ingestão
    t_extract = PythonOperator(
        task_id='extract_to_bronze',
        python_callable=extract_data
    )

    # Tarefa 2: Limpeza e Padronização
    t_silver = PythonOperator(
        task_id='bronze_to_silver',
        python_callable=process_silver
    )

    # Tarefa 3: KPIs e Tabela Final
    t_gold = PythonOperator(
        task_id='silver_to_gold',
        python_callable=process_gold
    )

    # Definição do Fluxo (Pipeline)
    t_extract >> t_silver >> t_gold