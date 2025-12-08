import pandas as pd

def safe_read_csv(path):
    try:
        return pd.read_csv(path)
    except Exception as e:
        print(f"[UTIL] Erro ao ler {path}: {e}")
        return pd.DataFrame()
