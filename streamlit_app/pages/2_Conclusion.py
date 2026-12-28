"""
pages/2_Conclusion.py
Key findings and recommendations.
"""

import streamlit as st

st.set_page_config(page_title="Customer Churn | Conclusion", layout="wide")
st.title("Conclusion")

st.markdown(
    """
    ### Key findings
    - About 20% of customers left.
    - Germany churns at about 32%, roughly double France and Spain.
    - Inactive members churn more (27%) than active members (14%).
    - Customers with 3 or 4 products churn far more than those with 2.

    ### Recommendations
    - Start retention offers for older, inactive customers.
    - Review the product experience of customers holding 3 or more products.
    - Investigate why Germany loses more customers.
    """
)
