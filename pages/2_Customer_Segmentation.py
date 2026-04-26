import streamlit as st
import pandas as pd
import plotly.express as px

from style import apply_style
apply_style()

# App title
st.title("👥 Customer Segmentation Dashboard")

# Load Excel data
with st.spinner("Loading dashboard..."):
    df = pd.read_excel("RFM_Output.xlsx")

# Create CustomerID (since dataset doesn't have it)
df = df.reset_index().rename(columns={"index": "CustomerID"})

# Sidebar filter section
st.sidebar.header("🔍 Filters")

# Multi-select filter for segments
selected_segment = st.sidebar.multiselect(
    "Select Segment",
    df["Segment"].unique(),
    default=df["Segment"].unique()
)

# Filter dataset
filtered_df = df[df["Segment"].isin(selected_segment)]

# Stop if no data
if filtered_df.empty:
    st.warning("No data available for selected filters")
    st.stop()

# Section title
st.markdown("## 📊 Customer Overview")

# Animated KPI cards
st.markdown("""
<style>
.kpi-card {
    background: linear-gradient(135deg, #1e293b, #312e81);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    color: white;
    transition: transform 0.3s ease;
}
.kpi-card:hover {
    transform: translateY(-8px) scale(1.05);
}
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

col1.markdown(f"""
<div class="kpi-card">
<h4>Total Customers</h4>
<h2>{len(filtered_df)}</h2>
</div>
""", unsafe_allow_html=True)

col2.markdown(f"""
<div class="kpi-card">
<h4>Best Customers</h4>
<h2>{(filtered_df["Segment"] == "Best Customers").sum()}</h2>
</div>
""", unsafe_allow_html=True)

col3.markdown(f"""
<div class="kpi-card">
<h4>At Risk</h4>
<h2>{(filtered_df["Segment"] == "At Risk").sum()}</h2>
</div>
""", unsafe_allow_html=True)

# Top 5 high value customers
st.subheader("🔥 Top 5 High Value Customers")

top_customers = filtered_df.sort_values(by="Monetary", ascending=False).head(5)

# Display dataframe with correct columns
st.dataframe(top_customers[["CustomerID", "Monetary", "Frequency"]], width="stretch")

# Highlight top customer
top_customer = filtered_df.loc[filtered_df["Monetary"].idxmax()]

st.success(
    f"🏆 Top Customer: ID {int(top_customer['CustomerID'])} | "
    f"Spent ₹{round(top_customer['Monetary'],2)} | "
    f"Orders: {int(top_customer['Frequency'])}"
)

# Calculate top 10 percent customers
top_10_percent = max(1, int(len(filtered_df) * 0.1))
st.info(f"⭐ Top {top_10_percent} customers contribute most revenue")

# Segment distribution preparation
segment_counts = filtered_df["Segment"].value_counts().reset_index()
segment_counts.columns = ["Segment", "Count"]

# Create two columns for better layout
col1, col2 = st.columns(2)

# Bar chart using Plotly
with col1:
    fig_bar = px.bar(
        segment_counts,
        x="Segment",
        y="Count",
        color="Segment",
        text="Count",
        title="Customer Segment Distribution"
    )

    fig_bar.update_layout(
        plot_bgcolor='#0E1117',
        paper_bgcolor='#0E1117',
        font=dict(color='white')
    )

    st.plotly_chart(fig_bar, width="stretch")

# Pie chart using Plotly (removed matplotlib completely)
with col2:
    fig_pie = px.pie(
        segment_counts,
        names="Segment",
        values="Count",
        title="Customer Segmentation Share"
    )

    fig_pie.update_layout(
        plot_bgcolor='#0E1117',
        paper_bgcolor='#0E1117',
        font=dict(color='white')
    )

    st.plotly_chart(fig_pie, width="stretch")

# RFM scatter plot for behavior analysis
st.subheader("📊 Customer Behavior Analysis")

fig_scatter = px.scatter(
    filtered_df,
    x="Frequency",
    y="Monetary",
    color="Segment",
    size="Monetary",
    hover_data=["Recency"],
    title="RFM-Based Customer Insights"
)

fig_scatter.update_layout(
    plot_bgcolor='#0E1117',
    paper_bgcolor='#0E1117',
    font=dict(color='white')
)

st.plotly_chart(fig_scatter, width="stretch")

# Display full data table
st.subheader("📋 Customer Data")
st.dataframe(filtered_df, width="stretch")