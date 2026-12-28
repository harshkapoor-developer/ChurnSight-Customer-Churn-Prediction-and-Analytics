"""
pages/1_EDA.py
Interactive charts with a country filter.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

from utils import load_data, kpi_row

st.set_page_config(page_title="Customer Churn | EDA", layout="wide")
st.title("Exploratory Data Analysis")

df = load_data()

# An empty selection means no filter.
with st.sidebar:
    countries = st.multiselect("Geography", sorted(df["Geography"].unique()))
if countries:
    df = df[df["Geography"].isin(countries)]

kpi_row(df)

# Churn rate for the chosen column.
column = st.selectbox("Churn rate by", ["Geography", "Gender", "NumOfProducts", "IsActiveMember", "HasCrCard"])
rate = df.groupby(column)["Exited"].mean()
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(rate.index.astype(str), rate.values)
ax.set_ylabel("Churn rate")
st.pyplot(fig)

# Age distribution of customers who stayed and left.
fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(data=df, x="Age", hue="Exited", kde=True, ax=ax)
st.pyplot(fig)
