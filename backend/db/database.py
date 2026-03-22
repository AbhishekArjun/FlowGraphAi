import sqlite3
import pandas as pd
from config import DB_PATH, DATA_DIR

conn = sqlite3.connect(DB_PATH, check_same_thread=False)

def load_data():
    print(f"Loading data from {DATA_DIR} into sqlite: {DB_PATH}")
    orders = pd.read_csv(f"{DATA_DIR}/orders.csv")
    deliveries = pd.read_csv(f"{DATA_DIR}/deliveries.csv")
    invoices = pd.read_csv(f"{DATA_DIR}/invoices.csv")
    payments = pd.read_csv(f"{DATA_DIR}/payments.csv")

    orders.to_sql("orders", conn, if_exists="replace", index=False)
    deliveries.to_sql("deliveries", conn, if_exists="replace", index=False)
    invoices.to_sql("invoices", conn, if_exists="replace", index=False)
    payments.to_sql("payments", conn, if_exists="replace", index=False)
    print("Data loaded successfully.")

def run_query(query: str):
    cursor = conn.cursor()
    cursor.execute(query)
    columns = [description[0] for description in cursor.description] if cursor.description else []
    results = cursor.fetchall()
    
    return [dict(zip(columns, row)) for row in results]
