import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Load data from SQLite
@st.cache_data
def load_data():
    conn = sqlite3.connect("data/jiji_smartphones.db")
    df = pd.read_sql("SELECT * FROM smartphones", conn)
    conn.close()
    return df

df = load_data()

# ===== Dashboard Layout =====
st.set_page_config(page_title="Jiji Smartphones Analytics", layout="wide")
st.title("📱 Jiji Smartphones Analytics Dashboard")

# ===== KPIs =====
total_phones = len(df)
avg_price = df["price"].mean()
min_price = df["price"].min()
max_price = df["price"].max()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Listings", f"{total_phones:,}")
col2.metric("Average Price (KSh)", f"{avg_price:,.0f}")
col3.metric("Cheapest Phone", f"KSh {min_price:,}")
col4.metric("Most Expensive", f"KSh {max_price:,}")

st.markdown("---")

# ===== Filters =====
col_f1, col_f2 = st.columns([2, 2])
with col_f1:
    max_price_filter = st.slider("Max Price", min_value=0, max_value=int(df["price"].max()), value=int(df["price"].max()))
with col_f2:
    search = st.text_input("Search by product name")

# Apply filters
filtered_df = df[df["price"] <= max_price_filter]
if search:
    filtered_df = filtered_df[filtered_df["product_name"].str.contains(search, case=False)]

# ===== Charts =====
chart_col1, chart_col2 = st.columns(2)

# Price distribution
with chart_col1:
    st.subheader("Price Distribution")
    fig, ax = plt.subplots()
    ax.hist(filtered_df["price"], bins=20, color="#4CAF50", edgecolor="black")
    ax.set_xlabel("Price (KSh)")
    ax.set_ylabel("Number of Phones")
    st.pyplot(fig)

# Average price per brand
# Average price per brand
import plotly.express as px

# Average price per brand - Interactive
with chart_col2:
    st.subheader("Average Price per Brand")
    # Extract brand (first word of product_name)
    filtered_df["brand"] = filtered_df["product_name"].str.split().str[0]
    brand_avg = (
        filtered_df.groupby("brand")["price"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
        .head(10)
    )

    fig2 = px.bar(
        brand_avg,
        x="brand",
        y="price",
        title="Top 10 Brands by Average Price",
        labels={"brand": "Brand", "price": "Avg Price (KSh)"},
        color="price",
        color_continuous_scale="Blues"
    )
    fig2.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig2, use_container_width=True)


st.markdown("---")

# ===== Top 10 Cheapest Phones =====
st.subheader("Top 10 Cheapest Phones")
st.table(filtered_df.sort_values("price").head(10))

# ===== Full Data Table =====
st.subheader("All Filtered Listings")
st.dataframe(filtered_df)
