import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="E-Commerce Dashboard", layout="wide")

# ---------------- TITLE ----------------
st.title("🛒 E-Commerce Sales Analytics Dashboard")
st.caption("📊 Interactive dashboard for analyzing sales, profit, and trends")

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/sales.csv", parse_dates=["date"])
    
    df["revenue"] = df["units"] * df["unit_price"] * (1 - df["discount"])
    df["cost"] = df["unit_price"] * 0.7
    df["profit"] = df["revenue"] - df["cost"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    
    return df

df = load_data()

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("🔍 Filters")

region = st.sidebar.selectbox("Select Region", ["All"] + list(df["region"].unique()))
category = st.sidebar.selectbox("Select Category", ["All"] + list(df["category"].unique()))

filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[filtered_df["region"] == region]

if category != "All":
    filtered_df = filtered_df[filtered_df["category"] == category]

# ---------------- KPI SECTION ----------------
st.subheader("📊 Key Metrics")

revenue = filtered_df["revenue"].sum()
profit = filtered_df["profit"].sum()
orders = len(filtered_df)
avg_order = filtered_df["revenue"].mean()
profit_margin = (profit / revenue * 100) if revenue != 0 else 0

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Revenue", f"${revenue:,.0f}")
col2.metric("Profit", f"${profit:,.0f}")
col3.metric("Orders", orders)
col4.metric("Avg Order", f"${avg_order:,.0f}")
col5.metric("Profit %", f"{profit_margin:.2f}%")

st.divider()

# ---------------- CHARTS ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📦 Revenue by Category")
    cat_data = df.groupby("category")["revenue"].sum()
    st.bar_chart(cat_data)
    st.write(cat_data)

with col2:
    st.subheader("📈 Monthly Revenue Trend")
    monthly = df.groupby("month")["revenue"].sum()
    st.line_chart(monthly)
    st.write(monthly)

# ---------------- SECOND ROW ----------------
col3, col4 = st.columns(2)

with col3:
    st.subheader("🌍 Revenue by Region")
    region_data = df.groupby("region")["revenue"].sum()
    st.bar_chart(region_data)
    st.write(region_data)

with col4:
    st.subheader("🏆 Top 5 Products")
    top_products = df.groupby("product")["revenue"].sum().nlargest(5)
    st.bar_chart(top_products)
    st.write(top_products)

st.divider()

# ---------------- REVENUE VS PROFIT ----------------
st.subheader("💰 Revenue vs Profit by Category")

comparison = pd.DataFrame({
    "Revenue": df.groupby("category")["revenue"].sum(),
    "Profit": df.groupby("category")["profit"].sum()
})

st.bar_chart(comparison)
st.write(comparison)

# ---------------- CUSTOMER TYPE ----------------
st.subheader("👥 Customer Type Distribution")

customer_data = df.groupby("customer_type")["revenue"].sum()
st.bar_chart(customer_data)
st.write(customer_data)

# ---------------- INSIGHTS ----------------
st.subheader("📌 Key Business Insights")

st.success(f"Top Category: {df.groupby('category')['revenue'].sum().idxmax()}")
st.success(f"Best Region: {df.groupby('region')['revenue'].sum().idxmax()}")
st.success(f"Best Product: {df.groupby('product')['revenue'].sum().idxmax()}")

# ---------------- DATA TABLE ----------------
st.subheader("📄 Filtered Data")
st.dataframe(filtered_df)