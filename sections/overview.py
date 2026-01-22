"""
Overview section of the Prostate dataset analysis.
"""
import streamlit as st


def render_overview(prostate):
    """
    Render the overview section with medical context and dataset information.

    Parameters:
    -----------
    prostate : pandas.DataFrame
        The prostate dataset
    """
    st.markdown('<h2 class = "section-header">Medical context</h2>',
                unsafe_allow_html=True)
    st.markdown("""
    **PSA (Prostate-Specific Antigen)** is a protein normally secreted by prostate cells.
Cancer cells produce about ten times more PSA than normal cells, making it a potential marker for prostate cancer screening.

However, PSA levels can also be influenced by other non-cancerous factors, such as:

* prostate volume,
* the presence of infections or inflammation,
* certain medical treatments.

It is therefore necessary to better understand the factors that influence PSA levels in order to improve their clinical interpretation.
            """)

    st.markdown('<h2 class = "section-header">Study goal</h2>',
                unsafe_allow_html=True)

    st.markdown("""
    The objective of this study is to **better understand the factors influencing PSA levels** in patients with prostate cancer.

    The data comes from patients who underwent **radical prostatectomy**, i.e., complete surgical removal of the prostate.
    Before the procedure, PSA levels were measured by a blood test, and the removed tissue was analyzed to characterize the cancer more precisely.
""")

    st.markdown('<h2 class="section-header">Dataset Overview</h2>',
                unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📊 Observations", prostate.shape[0])
    with col2:
        st.metric("📋 Variables", prostate.shape[1])
    with col3:
        st.metric("📈 Mean cancer vol", f"{prostate['vol'].mean():.1f}")
    with col4:
        st.metric("📉 Std vol", f"{prostate['vol'].std():.1f}")

    st.markdown("### Raw Data Preview")
    st.dataframe(prostate.style.background_gradient(
        cmap='Blues'), use_container_width=True)
