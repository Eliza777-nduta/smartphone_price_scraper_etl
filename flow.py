# flow.py
from prefect import flow, task
import pandas as pd
import os
import sqlite3
from extract import scrape_jiji_smartphones
from transform import transform_data
from load import load_to_sqlite

@task
def extract_task():
    return scrape_jiji_smartphones()

@task
def transform_task():
    return transform_data()

@task
def load_task():
    load_to_sqlite()

@task
def verify_outputs():
    raw_csv = "data/raw_listings.csv"
    cleaned_csv = "data/cleaned_listings.csv"
    db_path = "data/jiji_smartphones.db"
    table_name = "smartphones"

    def check_file_exists(path):
        if os.path.exists(path):
            print(f"✅ Found: {path}")
            return True
        else:
            print(f"❌ Missing: {path}")
            return False

    def preview_csv(path, n=5):
        try:
            df = pd.read_csv(path)
            print(f"\n📄 Preview of {path}:")
            print(df.head(n))
        except Exception as e:
            print(f"⚠️ Could not read {path}: {e}")

    def preview_sqlite(db_path, table_name, n=5):
        try:
            conn = sqlite3.connect(db_path)
            df = pd.read_sql(f"SELECT * FROM {table_name} LIMIT {n}", conn)
            print(f"\n🗄 Preview of {table_name} table from {db_path}:")
            print(df)
            conn.close()
        except Exception as e:
            print(f"⚠️ Could not query database {db_path}: {e}")

    if check_file_exists(raw_csv):
        preview_csv(raw_csv)

    if check_file_exists(cleaned_csv):
        preview_csv(cleaned_csv)

    if check_file_exists(db_path):
        preview_sqlite(db_path, table_name)

@flow(name="Daily_ETL_Flow")
def etl_flow():
    extract_task()
    transform_task()
    load_task()
    verify_outputs()

if __name__ == "__main__":
    etl_flow()
