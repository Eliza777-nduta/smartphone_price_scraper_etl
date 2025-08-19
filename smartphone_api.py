from fastapi import FastAPI
import sqlite3
import pandas as pd

app = FastAPI(title="Smartphone Scraper API")

DB_NAME = "jiji_smartphones.db"

def extract_transform():
    # Connect to SQLite DB
    conn = sqlite3.connect(DB_NAME)
    query = "SELECT * FROM smartphones"
    df = pd.read_sql_query(query, conn)
    conn.close()

    # Transform example: clean column names & filter
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    df = df.dropna(subset=["price"])  
    df["price"] = df["price"].astype(float)

    return df

@app.get("/smartphones")
def get_smartphones():
    df = extract_transform()
    return df.to_dict(orient="records")
