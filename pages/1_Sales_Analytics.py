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

# Sidebar filters
st.sidebar.header("📅 Filters")

min_date = df["InvoiceDate"].min()
max_date = df["InvoiceDate"].max()

start_date = st.sidebar.date_input("Start Date", min_date)
end_date = st.sidebar.date_input("End Date", max_date)

# 🚨 Prevent premature execution
if start_date is None or end_date is None:
    st.warning("Please select both start and end date")
    st.stop()

# 🚨 Validate range
if start_date > end_date:
    st.error("Start date must be before end date")
    st.stop()

# Apply filter only when valid
df = df[
    (df["InvoiceDate"] >= pd.to_datetime(start_date)) &
    (df["InvoiceDate"] <= pd.to_datetime(end_date))
]

# KPI metrics
col1, col2 = st.columns(2)

col1.metric("Total Revenue", round(df["TotalPrice"].sum(), 2))
col2.metric("Total Orders", len(df))


# Sales Trend
st.subheader("📈 Sales Trend")

sales = df.groupby("InvoiceDate")["TotalPrice"].sum()

# Convert series to dataframe
sales_df = sales.reset_index()

# Rename columns properly
sales_df.columns = ["InvoiceDate", "TotalSales"]

# Plot using dataframe
fig = px.line(
    sales_df,
    x="InvoiceDate",
    y="TotalSales",
    title="Daily Sales Trend"
)

# Add smooth animation
fig.update_layout(transition=dict(duration=800))

st.plotly_chart(fig, width="stretch")

# Top Days by sales
st.subheader("🏆 Top Sales Days")

top_days = sales.sort_values(ascending=False).head(10)

# Convert to dataframe
top_days_df = top_days.reset_index()

# Rename columns
top_days_df.columns = ["InvoiceDate", "Revenue"]

# Plot
fig2 = px.bar(
    top_days_df,
    x="Revenue",
    y="InvoiceDate",
    orientation="h",
    title="Top Revenue Days"
)

st.plotly_chart(fig2, width="stretch")