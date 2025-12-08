# Pipeline ELT com Airflow + DuckDB

Este projeto implementa um pipeline de dados completo utilizando **Apache Airflow**, **DuckDB** e a arquitetura **Medallion (Bronze → Silver → Gold)**. O objetivo é extrair, transformar e validar dados do dataset público "Gastos dos Deputados" do Brasil.io.

## 📁 Estrutura do Projeto

```
Pipeline-Airflow/
│
├── config/
│   └── config.json             # Configurações gerais do pipeline
│
├── dags/
│   └── elt_medallion_dag.py    # DAG principal do Airflow
│
├── src/
│   ├── __init__.py
│   ├── extract.py              # Download e carga Bronze
│   ├── bronze_to_silver.py     # Limpezas e padronizações
│   ├── silver_to_gold.py       # Agregações finais
│   ├── validate_gold.py        # Validações de qualidade
│   ├── pipeline.py             # Funções auxiliares
│   └── utils.py                # Suporte geral
│
├── requirements.txt            # Dependências para instalação
└── README.md                   # Este arquivo
```

---

## 🚀 Como Rodar o Projeto

A seguir estão os passos para ativar o Airflow localmente.

### 1️⃣ Criar diretórios esperados pelo Airflow

No terminal do VSCode:

```bash
mkdir dags logs plugins
```

### 2️⃣ Instalar dependências

Recomendado usar um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

Instale o Airflow e libs usadas no projeto:

```bash
pip install -r requirements.txt
```

### 3️⃣ Inicializar o Airflow

```bash
airflow db init
```

### 4️⃣ Criar usuário administrador

```bash
airflow users create \
    --username admin \
    --firstname Admin \
    --lastname User \
    --role Admin \
    --email admin@example.com \
    --password admin
```

### 5️⃣ Apontar a pasta `dags/` do projeto

No arquivo `airflow.cfg` (ou variáveis de ambiente), configure:

```
dags_folder = C:/estudos/Pipeline-Airflow/dags
```

### 6️⃣ Iniciar o Airflow Webserver

```bash
airflow webserver
```

Acesse no navegador:

```
http://localhost:8080
```

### 7️⃣ Iniciar o Scheduler

Em outro terminal:

```bash
airflow scheduler
```

---

## 🔄 Como o Pipeline Funciona

1. **Extract** → baixa os dados do Brasil.io e salva em DuckDB (camada Bronze).
2. **Bronze → Silver** → limpa, normaliza e remove inconsistências.
3. **Silver → Gold** → cria tabelas finais para análise.
4. **Validate** → confere qualidade dos dados.
5. O Airflow orquestra todas as etapas.

---

## 📦 Requirements

Exemplo básico:

```
apache-airflow
duckdb
pandas
requests
python-dotenv
```
