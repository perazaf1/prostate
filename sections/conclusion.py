"""
Conclusion section (to be implemented).
"""
import streamlit as st


def render_conclusion(prostate):
    """
    Render the conclusion section.

    Parameters:
    -----------
    prostate : pandas.DataFrame
        The prostate dataset
    """
    st.markdown('<h2 class="section-header">Conclusion</h2>',
                unsafe_allow_html=True)
    st.info("This section will contain the final conclusions.")
    st.write("Coming soon...")
