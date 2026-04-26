import streamlit as st
import pandas as pd
import plotly.express as px

from style import apply_style
apply_style()

# Title
st.title("📊 Sales Analytics Dashboard")

# Load same dataset used in forecast
df = pd.read_excel("daily_sales.xlsx")

# Convert date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Sidebar filter
st.sidebar.header("🔍 Filters")

date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["InvoiceDate"].min(), df["InvoiceDate"].max()]
)

df = df[
    (df["InvoiceDate"] >= pd.to_datetime(date_range[0])) &
    (df["InvoiceDate"] <= pd.to_datetime(date_range[1]))
]

# KPI metrics
col1, col2 = st.columns(2)

col1.metric("Total Revenue", round(df["TotalPrice"].sum(), 2))
col2.metric("Total Orders", len(df))


# Sales Trend
st.subheader("📈 Sales Trend")

sales = df.groupby("InvoiceDate")["TotalPrice"].sum()

fig = px.line(
    x=sales.index,
    y=sales.values,
    title="Daily Sales Trend"
)

# Add smooth animation
fig.update_layout(transition=dict(duration=800))

st.plotly_chart(fig, width="stretch")

# Top Days by sales
st.subheader("🏆 Top Sales Days")

top_days = sales.sort_values(ascending=False).head(10)

fig2 = px.bar(
    x=top_days.values,
    y=top_days.index,
    orientation='h',
    title="Top Revenue Days"
)

st.plotly_chart(fig2, width="stretch")