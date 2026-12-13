
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(
    BASE_DIR / "data" / "processed" / "cleaned_superstore.csv"
)

df["Order Date"] = pd.to_datetime(df["Order Date"])

st.set_page_config(
    page_title="Sales Intelligence Dashboard",
    layout="wide"
)

st.title("Enterprise Sales Intelligence Dashboard")
st.caption("Sales | Profit | Customers | Business Performance")

# KPI metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"${total_sales:,.0f}")
c2.metric("Total Profit", f"${total_profit:,.0f}")
c3.metric("Total Orders", f"{total_orders:,}")
c4.metric("Customers", f"{total_customers:,}")

# Region analysis
st.subheader("Sales by Region")

region = df.groupby("Region", as_index=False)["Sales"].sum()

fig1 = px.bar(
    region,
    x="Region",
    y="Sales",
    color="Region",
    title="Regional Sales Performance"
)

st.plotly_chart(fig1, use_container_width=True)

# Category analysis
st.subheader("Category Performance")

category = df.groupby("Category", as_index=False)[
    ["Sales", "Profit"]
].sum()

fig2 = px.bar(
    category,
    x="Category",
    y=["Sales", "Profit"],
    barmode="group"
)

st.plotly_chart(fig2, use_container_width=True)

# Monthly revenue
st.subheader("Monthly Revenue Trend")

monthly = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

monthly["Month"] = monthly["Order Date"].astype(str)

fig3 = px.line(
    monthly,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig3, use_container_width=True)

# Customer segmentation
rfm_path = BASE_DIR / "data" / "processed" / "customer_segments.csv"

if rfm_path.exists():
    rfm = pd.read_csv(rfm_path)

    segments = rfm["Segment"].value_counts().reset_index()
    segments.columns = ["Segment", "Customers"]

    st.subheader("Customer Segmentation")

    fig4 = px.pie(
        segments,
        names="Segment",
        values="Customers",
        hole=0.4
    )

    st.plotly_chart(fig4, use_container_width=True)

# Forecast
forecast_path = BASE_DIR / "data" / "processed" / "revenue_forecast.csv"

if forecast_path.exists():
    forecast = pd.read_csv(forecast_path)

    st.subheader("Revenue Forecast")

    st.dataframe(forecast, use_container_width=True)

st.success("Sales Intelligence Dashboard Loaded Successfully!")
