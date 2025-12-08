# Usa a imagem oficial do Airflow como base
FROM apache/airflow:2.9.2

# Copia seu arquivo de requisitos para dentro do container
COPY requirements.txt /requirements.txt

# Instala as bibliotecas extras (DuckDB, Pandas, etc)
RUN pip install --no-cache-dir -r /requirements.txt

# Garante que o Python do Airflow enxergue sua pasta 'src'
ENV PYTHONPATH="${PYTHONPATH}:/opt/airflow"