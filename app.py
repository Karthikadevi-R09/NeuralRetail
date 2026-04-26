import streamlit as st

st.markdown("""
<style>

/* Main background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0E1117, #1a1f2e);
    color: white;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #1f2937);
}

/* Cards */
.metric-card {
    background: linear-gradient(135deg, #1E222A, #2a2f45);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0px 0px 15px rgba(0,0,0,0.6);
    transition: 0.3s;
}

/* Hover effect */
.metric-card:hover {
    transform: scale(1.05);
}

/* Titles */
h1, h2, h3 {
    color: #a78bfa;
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="NeuralRetail Dashboard", layout="wide")

st.title("📊 NeuralRetail Dashboard")
st.markdown("## AI-Powered Sales & Customer Intelligence Platform")

st.write("""
### Welcome!

This dashboard provides:

- 📊 Customer Segmentation (RFM Analysis)
- 📈 Sales Forecasting Insights

👉 Use the sidebar to navigate between pages.
""")