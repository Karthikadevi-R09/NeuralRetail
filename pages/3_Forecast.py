import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from style import apply_style
apply_style()

from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

import joblib

model = joblib.load("sales_forecast_model.pkl")

# Title
st.title("📈 Sales Forecast Dashboard")

# Load dataset
df = pd.read_excel("daily_sales.xlsx")

# Convert to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Sidebar filters
st.sidebar.header("📅 Forecast Filters")

date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["InvoiceDate"].min(), df["InvoiceDate"].max()]
)

# Apply date filter
df = df[
    (df["InvoiceDate"] >= pd.to_datetime(date_range[0])) &
    (df["InvoiceDate"] <= pd.to_datetime(date_range[1]))
]

# Stop if no data
if df.empty:
    st.warning("No data available for selected date range")
    st.stop()

# Feature engineering (lag + rolling)
df["Lag_1"] = df["TotalPrice"].shift(1)
df["Lag_7"] = df["TotalPrice"].shift(7)
df["Rolling_Mean_7"] = df["TotalPrice"].rolling(7).mean()
df["Rolling_Mean_30"] = df["TotalPrice"].rolling(30).mean()

# Remove null values after feature creation
df = df.dropna()

# Model training
X = df[["Lag_1", "Lag_7", "Rolling_Mean_7", "Rolling_Mean_30"]]
y = df["TotalPrice"]



# Predictions on existing data
df["Predicted"] = model.predict(X)

mae = mean_absolute_error(df["TotalPrice"], df["Predicted"])
rmse = np.sqrt(mean_squared_error(df["TotalPrice"], df["Predicted"]))

# Future prediction (next 7 days)
last_data = df.iloc[-1:].copy()
future_predictions = []

for i in range(7):
    pred = model.predict(last_data[["Lag_1", "Lag_7", "Rolling_Mean_7", "Rolling_Mean_30"]])[0]
    future_predictions.append(pred)

    # Update lag features for next step
    new_row = last_data.copy()
    new_row["Lag_1"] = pred
    new_row["Lag_7"] = last_data["Lag_1"].values[0]
    new_row["Rolling_Mean_7"] = (last_data["Rolling_Mean_7"].values[0]*6 + pred)/7
    new_row["Rolling_Mean_30"] = (last_data["Rolling_Mean_30"].values[0]*29 + pred)/30

    last_data = new_row

# Generate future dates
last_date = df["InvoiceDate"].max()
future_dates = pd.date_range(start=last_date, periods=8, freq="D")[1:]

# Create future dataframe
future_df = pd.DataFrame({
    "InvoiceDate": future_dates,
    "Future_Prediction": future_predictions
})

# Section title
st.markdown("## 📊 Forecast Overview")

# KPI metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Avg Sales", round(df["TotalPrice"].mean(), 2))
col2.metric("Max Sales", round(df["TotalPrice"].max(), 2))
col3.metric("Min Sales", round(df["TotalPrice"].min(), 2))
col4.metric("Next Day Forecast", round(future_predictions[0], 2))
#MAE & RMSE
st.markdown("## 📊 Model Performance")

col5, col6 = st.columns(2)

col5.metric("MAE (Mean Absolute Error)", round(mae, 2))
col6.metric("RMSE (Root Mean Squared Error)", round(rmse, 2))

# Inventory section
st.markdown("## 📦 Inventory Recommendation")

col1, col2 = st.columns(2)

stock = future_df["Future_Prediction"].sum()

col1.metric("Recommended Stock (Next 7 Days)", round(stock, 2))

col2.metric("Avg Daily Demand", round(future_df["Future_Prediction"].mean(), 2))

# Interactive Plotly graph
st.subheader("📊 Sales Forecast Visualization")

fig = go.Figure()

# Actual sales
fig.add_trace(go.Scatter(
    x=df["InvoiceDate"],
    y=df["TotalPrice"],
    mode='lines',
    name='Actual'
))

# Predicted values
fig.add_trace(go.Scatter(
    x=df["InvoiceDate"],
    y=df["Predicted"],
    mode='lines',
    name='Predicted',
    line=dict(dash='dash')
))

# Future forecast
fig.add_trace(go.Scatter(
    x=future_df["InvoiceDate"],
    y=future_df["Future_Prediction"],
    mode='lines+markers',
    name='Future',
    line=dict(dash='dot')
))

# Layout styling
fig.update_layout(
    plot_bgcolor='#0E1117',
    paper_bgcolor='#0E1117',
    font=dict(color='white'),
    hovermode='x unified',
    xaxis_title="Date",
    yaxis_title="Sales",
    transition=dict(duration=1000)
)

st.plotly_chart(fig, width="stretch")

# Future prediction table
st.subheader("🔮 Future Sales Prediction (Next 7 Days)")
st.dataframe(future_df, width="stretch")

# Download button
st.download_button(
    label="📥 Download Forecast Data",
    data=future_df.to_csv(index=False),
    file_name="future_sales_forecast.csv",
    mime="text/csv"
)

# Business insights
st.subheader("📌 Business Insights")

st.write("""
- Sales show seasonal trends  
- Lag features capture recent behavior  
- Rolling averages smooth fluctuations  
- Forecast helps in demand planning and inventory optimization  
""")