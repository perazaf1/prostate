"""
Linear regression section (to be implemented).
"""
import streamlit as st


def render_linear_regression(prostate):
    """
    Render the linear regression section.

    Parameters:
    -----------
    prostate : pandas.DataFrame
        The prostate dataset
    """
    st.markdown('<h2 class="section-header">Linear Regression</h2>',
                unsafe_allow_html=True)
    st.info("This section will contain linear regression analysis.")
    st.write("Coming soon...")
