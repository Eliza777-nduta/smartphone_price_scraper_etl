import pandas as pd
import os
import re

def clean_price(price_str):
    if pd.isna(price_str):
        return None
    # Remove currency symbol and commas, keep only digits
    price_str = re.sub(r"[^\d]", "", price_str)
    return int(price_str) if price_str.isdigit() else None

def transform_data():
    # Read raw data
    raw_path = "data/raw_listings.csv"
    df = pd.read_csv(raw_path)

    # Clean price column
    df["price"] = df["price"].apply(clean_price)

    # Drop rows with missing price or product name
    df = df.dropna(subset=["price", "product_name"])

    # Standardize product name (remove extra spaces)
    df["product_name"] = df["product_name"].str.strip()

    # Save cleaned file
    os.makedirs("data", exist_ok=True)
    cleaned_path = "data/cleaned_listings.csv"
    df.to_csv(cleaned_path, index=False)

    print(f"✅ Cleaned data saved to {cleaned_path}")
    return df

if __name__ == "__main__":
    df_clean = transform_data()
    print(df_clean.head(10))
