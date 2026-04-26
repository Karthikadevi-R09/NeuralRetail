import streamlit as st
import pandas as pd
import plotly.express as px

from style import apply_style
apply_style()

# Load dataset
df = pd.read_excel("RFM_Output.xlsx")

# Convert date if needed (skip if not present)
# df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

st.title("⚠️ Customer Churn Analysis")

# Create CustomerID if missing
df = df.reset_index().rename(columns={"index": "CustomerID"})

# Using Recency directly (since my dataset is RFM)
# Customers with Recency > 30 are considered churned
df["Churn"] = df["Recency"] > 30

# Create churn dataframe
churn_df = df[["CustomerID", "Churn"]]

# Display data
st.dataframe(churn_df)

# Visualization
churn_counts = churn_df["Churn"].value_counts().reset_index()
churn_counts.columns = ["Churn", "Count"]

fig = px.bar(
    churn_counts,
    x="Churn",
    y="Count",
    color="Churn",
    title="Churn Distribution"
)

st.plotly_chart(fig, width="stretch")