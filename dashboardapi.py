import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_NAME = "jiji_smartphones.db"

def load_data():
    conn = sqlite3.connect(DB_NAME)
    query = "SELECT * FROM smartphones"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

st.title("📱 Smartphone Prices Dashboard")

df = load_data()

if df.empty:
    st.warning("No data found in database.")
else:
    st.subheader("Data Preview")
    st.dataframe(df.head())

    # Price distribution
    st.subheader("Price Distribution")
    fig, ax = plt.subplots()
    df["price"].astype(float).hist(bins=30, ax=ax)
    ax.set_xlabel("Price")
    ax.set_ylabel("Count")
    st.pyplot(fig)

    # Top 10 most common brands
    st.subheader("Top 10 Brands")
    if "brand" in df.columns:
        brand_counts = df["brand"].value_counts().head(10)
        st.bar_chart(brand_counts)
