import duckdb
import os

def process_silver(**kwargs):
    # Configuração de caminhos
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data'))
    input_path = os.path.join(base_dir, 'bronze', 'Ano-2023.csv')
    output_dir = os.path.join(base_dir, 'silver')
    output_path = os.path.join(output_dir, 'gastos_limpos.parquet')
    
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Lendo dados de: {input_path}")
    
    # Conexão DuckDB em memória
    con = duckdb.connect(database=':memory:')
    
    # Query de Transformação:
    # 1. Lê CSV com separador ';' (padrão Brasil)
    # 2. Renomeia colunas
    # 3. Filtra gastos negativos (estornos podem sujar análise básica)
    query = f"""
        SELECT 
            txNomeParlamentar as nome_parlamentar,
            cpf as cpf_parlamentar,
            sgUF as uf,
            sgPartido as partido,
            txtDescricao as tipo_despesa,
            txtFornecedor as fornecedor,
            vlrLiquido as valor_liquido,
            datEmissao as data_emissao,
            numAno as ano,
            numMes as mes
        FROM read_csv_auto('{input_path}', sep=';')
        WHERE vlrLiquido > 0
          AND txNomeParlamentar IS NOT NULL
    """
    
    # Executa a query e salva direto em Parquet (Overwrite se existir)
    print("Executando transformação e salvando em Parquet...")
    con.sql(f"COPY ({query}) TO '{output_path}' (FORMAT PARQUET)")
    
    print(f"Camada Silver gerada com sucesso em: {output_path}")

if __name__ == "__main__":
    process_silver()