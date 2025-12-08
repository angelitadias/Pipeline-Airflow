from src.extract import fetch_raw_dataset
from src.bronze_to_silver import bronze_to_silver
from src.silver_to_gold import silver_to_gold
from src.validate_gold import validate_gold

def fetch_and_save_raw_data():
    return fetch_raw_dataset()

def process_raw_to_bronze():
    return "data/bronze/raw.csv"

def process_bronze_to_silver():
    return bronze_to_silver()

def process_silver_to_gold():
    gold_path = silver_to_gold()
    validate_gold(gold_path)
    return gold_path
