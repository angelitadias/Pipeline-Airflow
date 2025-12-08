import pandas as pd

def validate_gold(gold_path="data/gold/gastos_aggregated.csv"):
    """Validações básicas antes de publicar o GOLD."""
    
    df = pd.read_csv(gold_path)

    if df.empty:
        raise Exception("[VALIDATE] Gold está vazio!")

    if df["total_gasto"].min() < 0:
        raise Exception("[VALIDATE] Existem valores negativos no GOLD!")

    print("[VALIDATE] Gold validado com sucesso.")
    return True