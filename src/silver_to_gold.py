import duckdb
import os

def process_gold(**kwargs):
    # Configuração de caminhos
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data'))
    input_path = os.path.join(base_dir, 'silver', 'gastos_limpos.parquet')
    output_dir = os.path.join(base_dir, 'gold')
    output_path = os.path.join(output_dir, 'kpis_parlamentares.parquet')
    
    os.makedirs(output_dir, exist_ok=True)
    
    print("Calculando KPIs de Negócio...")
    
    con = duckdb.connect(database=':memory:')
    
    # Query Analítica (KPIs)
    # KPI 1: Total gasto por deputado
    # KPI 2: Ticket Médio (valor médio de uma nota fiscal)
    # KPI 3: Maior despesa única
    # KPI 4: Quantidade de despesas lançadas
    query_kpi = f"""
        SELECT 
            nome_parlamentar,
            partido,
            uf,
            COUNT(*) as total_notas_fiscais,
            ROUND(SUM(valor_liquido), 2) as valor_total_gasto,
            ROUND(AVG(valor_liquido), 2) as ticket_medio_despesa,
            ROUND(MAX(valor_liquido), 2) as maior_despesa_unica,
            COUNT(DISTINCT fornecedor) as qtd_fornecedores_distintos
        FROM read_parquet('{input_path}')
        GROUP BY nome_parlamentar, partido, uf
        ORDER BY valor_total_gasto DESC
    """
    
    # Salva a tabela Gold
    con.sql(f"COPY ({query_kpi}) TO '{output_path}' (FORMAT PARQUET)")
    
    # (Opcional) Exportar também para CSV para você abrir no Excel facilmente
    csv_path = output_path.replace('.parquet', '.csv')
    con.sql(f"COPY ({query_kpi}) TO '{csv_path}' (FORMAT CSV, HEADER TRUE)")
    
    print(f"Camada Gold gerada com sucesso em: {output_path}")
    print(f"Cópia CSV disponível em: {csv_path}")

if __name__ == "__main__":
    process_gold()