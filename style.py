import streamlit as st

def apply_style():
    st.markdown("""
    <style>

    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #0E1117, #1a1f2e);
        color: white;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111827, #1f2937);
    }

    h1, h2, h3 {
        background: linear-gradient(90deg, #a78bfa, #38bdf8);
        -webkit-background-clip: text;
        color: transparent;
    }

    .kpi-card {
        background: linear-gradient(135deg, #1e293b, #312e81);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        transition: 0.3s;
    }

    .kpi-card:hover {
        transform: scale(1.05);
    }

    </style>
    """, unsafe_allow_html=True)