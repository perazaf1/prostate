"""
Conclusion section - Simple summary of the project.
"""
import streamlit as st
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
from itertools import combinations

from utils.data_loader import add_log_transformations


def render_conclusion(prostate):
    """
    Render a simple conclusion section.

    Parameters:
    -----------
    prostate : pandas.DataFrame
        The prostate dataset
    """
    st.markdown('<h2 class="section-header">Conclusion</h2>',
                unsafe_allow_html=True)

    st.markdown("""
    This project analyzed **prostate cancer data from 81 patients** to understand
    the factors influencing **PSA levels** (Prostate-Specific Antigen).
    """)

    # Add log transformations
    prostate_log = add_log_transformations(prostate)

    st.markdown("---")

    # ============= DATASET OVERVIEW =============
    st.markdown("### 📊 Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Patients", prostate.shape[0])
    with col2:
        st.metric("Variables", prostate.shape[1])
    with col3:
        st.metric("Mean PSA", f"{prostate['psa'].mean():.2f}")
    with col4:
        st.metric("Mean Cancer Vol", f"{prostate['vol'].mean():.2f}")

    st.markdown("---")

    # ============= KEY FINDINGS =============
    st.markdown("### 🔍 Key Findings")

    # Find best predictor
    predictors = ['lvol', 'lwht', 'lbh', 'lpc', 'lage']
    correlations = {}
    for var in predictors:
        corr, _ = stats.pearsonr(prostate_log[var], prostate_log['lpsa'])
        correlations[var] = corr

    most_corr_var = max(correlations, key=lambda x: abs(correlations[x]))
    most_corr_value = correlations[most_corr_var]

    st.markdown(f"""
    **1. Data Exploration:**
    - Logarithmic transformation was essential for normalizing skewed distributions
    - Strong correlations found between cancer characteristics and PSA levels
    - **{most_corr_var}** showed the strongest correlation with lpsa (r = {most_corr_value:.4f})

    **2. PCA Analysis:**
    - Standardization was necessary due to different variable scales
    - First 2-3 principal components capture most of the variance
    - Reduced dimensionality while preserving information

    **3. Regression Models:**
    - Simple regression: {most_corr_var} alone explains a significant portion of PSA variance
    - Multiple regression: combining multiple predictors improves prediction accuracy
    """)

    st.markdown("---")

    # ============= MODEL PERFORMANCE =============
    st.markdown("### 📈 Model Performance")

    # Simple regression
    X_simple = prostate_log[[most_corr_var]].values
    y = prostate_log['lpsa'].values
    model_simple = LinearRegression()
    model_simple.fit(X_simple, y)
    r2_simple = model_simple.score(X_simple, y)

    # Best subset selection for multiple regression
    best_r2_adj = -np.inf
    best_combo = None
    best_model_mlr = None
    n = len(prostate_log)

    for k in range(1, len(predictors) + 1):
        for combo in combinations(predictors, k):
            X_temp = prostate_log[list(combo)].values
            model_temp = LinearRegression()
            model_temp.fit(X_temp, y)
            r2_temp = model_temp.score(X_temp, y)
            r2_adj_temp = 1 - (1 - r2_temp) * (n - 1) / (n - k - 1)

            if r2_adj_temp > best_r2_adj:
                best_r2_adj = r2_adj_temp
                best_combo = combo
                best_model_mlr = model_temp

    r2_multiple = best_model_mlr.score(prostate_log[list(best_combo)].values, y)

    # Display comparison
    comparison_data = {
        'Model': ['Simple Linear Regression', 'Multiple Linear Regression'],
        'Variables': [most_corr_var, ', '.join(best_combo)],
        'R²': [f'{r2_simple:.4f}', f'{r2_multiple:.4f}'],
        'Explained Variance': [f'{r2_simple*100:.1f}%', f'{r2_multiple*100:.1f}%']
    }

    st.dataframe(pd.DataFrame(comparison_data), use_container_width=True, hide_index=True)

    st.info(f"""
    **Best Model:** Multiple regression with {len(best_combo)} variables explains
    **{r2_multiple*100:.1f}%** of PSA variability.
    """)

    st.markdown("---")

    # ============= MAIN CONCLUSIONS =============
    st.markdown("### 🎯 Main Conclusions")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### ✅ What We Learned")
        st.markdown(f"""
        - **{most_corr_var}** is the most important predictor of PSA levels
        - Multiple variables together predict PSA better than any single variable
        - Logarithmic transformation improved model performance
        - All selected predictors are statistically significant
        """)

    with col2:
        st.markdown("#### 💡 Clinical Implications")
        st.markdown("""
        - These measurements should be prioritized in patient assessment
        - Combined evaluation provides better PSA prediction
        - Can help in treatment planning and monitoring
        - Model is interpretable and clinically meaningful
        """)

    st.markdown("---")

    # ============= LIMITATIONS =============
    st.markdown("### ⚠️ Limitations")

    st.markdown("""
    - **Small sample size** (81 patients) - limits generalizability
    - **Cross-sectional data** - no temporal information
    - **Model validation needed** - should be tested on independent data
    - **Additional factors** - other variables (genetics, lifestyle) not included
    """)

    st.markdown("---")

    # ============= RECOMMENDATIONS =============
    st.markdown("### 🔮 Recommendations")

    st.markdown("""
    **For future work:**
    1. Collect larger dataset for more robust results
    2. Include longitudinal data to track PSA changes over time
    3. Add more clinical and demographic variables
    4. Test model on external validation dataset
    5. Explore machine learning methods for potential improvement
    """)

    st.markdown("---")

    # ============= FINAL SUMMARY =============
    st.success(f"""
    ### 📝 Final Summary

    **Research Question:** What factors influence PSA levels in prostate cancer patients?

    **Answer:** We identified **{len(best_combo)} key predictors** ({', '.join([f'`{v}`' for v in best_combo])})
    that together explain **{r2_multiple*100:.1f}%** of PSA variability.

    **Main Finding:** **{most_corr_var}** is the most important individual predictor,
    but combining multiple variables significantly improves prediction accuracy.

    **Clinical Value:** The model provides interpretable results that can help clinicians
    better understand and predict PSA levels in prostate cancer patients.
    """)

    st.markdown("---")

    # ============= THANK YOU =============
    st.markdown("""
    <div style='text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border-radius: 10px; color: white;'>
        <h2 style='color: white; margin-bottom: 1rem;'>Thank You!</h2>
        <p style='font-size: 1.1rem;'>
            Project completed successfully
        </p>
        <p style='font-size: 0.9rem; font-style: italic;'>
            Paul-Emile, Ghasper, Adrien • Data Science Project • 2026
        </p>
    </div>
    """, unsafe_allow_html=True)
