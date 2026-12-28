"""
Home.py - Introduction page.
Run with:  python -m streamlit run Home.py
"""

import streamlit as st
from utils import load_data, kpi_row

st.set_page_config(page_title="Customer Churn | Introduction", layout="wide")

st.title("Customer Churn Analysis")
st.markdown("Which bank customers are likely to leave, and why?")

st.markdown(
    """
    | Page | What it covers |
    |---|---|
    | **Home** *(this page)* | Business context and dataset |
    | **1. EDA** | Churn by country, gender, products and age |
    | **2. Conclusion** | Key findings and recommendations |
    | **3. Prediction** | Churn probability for one customer |
    """
)

df = load_data()
kpi_row(df)
st.dataframe(df.head(10))
