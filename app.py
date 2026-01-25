"""
Prostate Dataset Analysis - Main Application
A Streamlit dashboard for analyzing prostate cancer data.
"""
import streamlit as st

from config.constants import VARIABLE_DESCRIPTIONS
from utils.data_loader import load_data
from sections.overview import render_overview
from sections.data_exploration import render_data_exploration
from sections.pca_analysis import render_pca_analysis
from sections.linear_regression import render_linear_regression
from sections.multiple_linear_regression import render_multiple_linear_regression
from sections.conclusion import render_conclusion


# ============= PAGE CONFIGURATION =============
st.set_page_config(
    page_title="Data science project : prostate dataset",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============= CUSTOM CSS =============
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
        padding: 1rem;
        background: linear-gradient(90deg, #E3F2FD 0%, #BBDEFB 100%);
        border-radius: 10px;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #1565C0;
        border-left: 4px solid #1E88E5;
        padding-left: 10px;
        margin: 1.5rem 0 1rem 0;
    }
    .header {
        font-size: 0.8rem;
        font-weight: 200;
        color: #1565C0;
        padding-left: 5px;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .info-box {
        background-color: #E8F5E9;
        border-left: 4px solid #4CAF50;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #FFF3E0;
        border-left: 4px solid #FF9800;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 10px;
    }
    .stCaption {
        font-size: 0.9rem;
        color: #666;
        font-style: italic;
        margin-bottom: 1rem;
    }
    div[data-testid="stExpander"] {
        border: 1px solid #E0E0E0;
        border-radius: 8px;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ============= LOAD DATA =============
prostate = load_data()

# ============= SIDEBAR =============
with st.sidebar:
    st.markdown('## Navigation')

    section = st.radio(
        "Go to section:",
        ["🏠 Overview", "📈 Data exploration - descriptive statistics", "🔗 Correlations - PCA",
            "📉 Linear regression", "🎯 Multiple linear regression", "📋 Conlusion"]
    )
    st.markdown("---")
    st.markdown("### 📁 Dataset Info")
    st.info(
        f"**Observations:** {prostate.shape[0]}\n\n**Variables:** {prostate.shape[1]}")
    st.markdown("---")
    st.markdown("### 🔬 Variables")
    st.markdown(VARIABLE_DESCRIPTIONS)

# ============= MAIN CONTENT =============
st.markdown('<h1 class="main-header">Prostate dataset analysis</h1>',
            unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666;">Paul-Emile, Ghasper, Adrien</p>',
            unsafe_allow_html=True)

# ============= RENDER SELECTED SECTION =============
if section == "🏠 Overview":
    render_overview(prostate)

elif section == "📈 Data exploration - descriptive statistics":
    render_data_exploration(prostate)

elif section == "🔗 Correlations - PCA":
    render_pca_analysis(prostate)

elif section == "📉 Linear regression":
    render_linear_regression(prostate)

elif section == "🎯 Multiple linear regression":
    render_multiple_linear_regression(prostate)

elif section == "📋 Conlusion":
    render_conclusion(prostate)
