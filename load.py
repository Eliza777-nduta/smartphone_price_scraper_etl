import pandas as pd
import sqlite3

def load_to_sqlite():
    # Read the raw data
    df = pd.read_csv("data/raw_listings.csv")

    # Connect to SQLite (creates file if it doesn’t exist)
    conn = sqlite3.connect("data/jiji_smartphones.db")
    cursor = conn.cursor()

    # Drop the table if it exists (so we always start fresh)
    cursor.execute("DROP TABLE IF EXISTS smartphones")

    # Create the table with schema that matches extract.py output
    cursor.execute("""
    CREATE TABLE smartphones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        price TEXT,
        date_collected TEXT
    )
    """)

    # Insert data row by row
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO smartphones (product_name, price, date_collected)
            VALUES (?, ?, ?)
        """, (
            row.get("product_name"),
            row.get("price"),
            row.get("date_collected")
        ))

    conn.commit()
    conn.close()
    print("✅ Table 'smartphones' created and data loaded successfully!")

if __name__ == "__main__":
    load_to_sqlite()
