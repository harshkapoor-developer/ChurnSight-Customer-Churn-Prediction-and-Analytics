"""
utils.py
Shared helpers for the Churn Streamlit app.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

CSV_PATH = Path(__file__).resolve().parent.parent / "Churn_Modelling.csv"


# cache_data avoids reading the CSV again on every rerun.
@st.cache_data
def load_data():
    """Loads the churn data and drops the identifier columns."""
    df = pd.read_csv(CSV_PATH)
    return df.drop(columns=["RowNumber", "CustomerId", "Surname"])


def kpi_row(df):
    """Shows the headline numbers."""
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Customers", f"{len(df):,}")
    col2.metric("Churn rate", f"{df['Exited'].mean():.1%}")
    col3.metric("Average age", f"{df['Age'].mean():.1f}")
    col4.metric("Active members", f"{df['IsActiveMember'].mean():.1%}")
