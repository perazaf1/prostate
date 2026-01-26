"""
Confidence intervals section (to be implemented).
"""
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from itertools import combinations
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import scipy.stats as stats
import warnings
warnings.filterwarnings('ignore')


def render_multiple_linear_regression(prostate):
    """
    Render the multiple linear regression section.

    Parameters:
    -----------
    prostate : pandas.DataFrame
        The prostate dataset
    """
    st.markdown('<h2 class="section-header">2.4.2 Multiple Linear Regression</h2>',
                unsafe_allow_html=True)
    
    # Logarithmic transformation (except age)
    prostate['lvol'] = np.log(prostate['vol'])
    prostate['lwht'] = np.log(prostate['wht'])
    prostate['lbh'] = np.log(prostate['bh'])
    prostate['lpc'] = np.log(prostate['pc'])
    prostate['lpsa'] = np.log(prostate['psa'])

    # Transformed variables for analysis
    features = ['lvol', 'lwht', 'age', 'lbh', 'lpc']
    target = 'lpsa'

    # ============================================================================
    # MULTICOLLINEARITY ANALYSIS - Correlation Heatmap
    # ============================================================================
    st.markdown("### Multicollinearity Analysis")
    st.caption("Correlation heatmap to detect relationships between predictor variables")
    
    # Create correlation matrix for all variables
    all_vars = features + [target]
    corr_matrix = prostate[all_vars].corr()
    
    # Create heatmap
    fig, ax = plt.subplots(figsize=(10, 8), facecolor='#FAFAFA')
    
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
    
    sns.heatmap(corr_matrix, 
                annot=True, 
                fmt=".2f", 
                cmap="RdBu_r",
                vmin=-1, 
                vmax=1,
                center=0,
                square=True,
                linewidths=2,
                cbar_kws={"label": "Correlation coefficient", "shrink": 0.8},
                annot_kws={"size": 11, "weight": "bold"},
                ax=ax)
    
    ax.set_title("Correlation Matrix - Multicollinearity Detection", 
                 fontsize=14, fontweight='bold', color='#1565C0', pad=15)
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Interpretation
    with st.expander("📊 Interpretation of Multicollinearity"):
        st.markdown("""
        **Why check for multicollinearity?**
        - High correlation between predictors can **destabilize** coefficient estimates
        - It inflates standard errors, making hypothesis tests unreliable
        - A correlation > 0.7 between two predictors may indicate problematic multicollinearity
        
        **Key observations:**
        - Variables with high mutual correlation may provide **redundant** information
        - This helps justify the use of **feature selection** methods like Best Subset Selection
        """)

    st.markdown("---")
    st.subheader("Feature Selection")

    # ============================================================================
    # QUESTION 1: Best Subset Selection
    # ============================================================================
    st.markdown("### Question 1: Best Subset Selection")
    
    with st.spinner("Computing best models..."):
        best_models = {}
        n = len(prostate)

        for k in range(1, 6):
            best_r2_adj = -np.inf
            best_combo = None
            best_model = None
            best_r2 = None
            
            # Test all combinations of k predictors
            for combo in combinations(features, k):
                X = prostate[list(combo)]
                y = prostate[target]
                
                # Fit the model
                model = LinearRegression()
                model.fit(X, y)
                
                # Calculate R² and adjusted R²
                y_pred = model.predict(X)
                r2 = r2_score(y, y_pred)
                r2_adj = 1 - (1 - r2) * (n - 1) / (n - k - 1)
                
                # Keep the best model for k predictors
                if r2_adj > best_r2_adj:
                    best_r2_adj = r2_adj
                    best_combo = combo
                    best_model = model
                    best_r2 = r2
            
            best_models[k] = {
                'features': best_combo,
                'model': best_model,
                'r2': best_r2,
                'r2_adj': best_r2_adj
            }

    # Display results for each k
    st.write("**Best models for each number of predictors:**")
    
    results_data = []
    for k in range(1, 6):
        results_data.append({
            'Number of predictors': k,
            'Variables': ', '.join(best_models[k]['features']),
            'R²': f"{best_models[k]['r2']:.4f}",
            'Adjusted R²': f"{best_models[k]['r2_adj']:.4f}"
        })
    
    st.dataframe(pd.DataFrame(results_data), use_container_width=True)

    # Find the best overall model
    best_k = max(best_models, key=lambda k: best_models[k]['r2_adj'])
    best_overall = best_models[best_k]

    st.success(f"**Best model selected: {best_k} predictors**")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("R²", f"{best_overall['r2']:.4f}")
    with col2:
        st.metric("Adjusted R²", f"{best_overall['r2_adj']:.4f}")
    
    st.info(f"**Selected variables:** {', '.join(best_overall['features'])}")

    # ============================================================================
    # QUESTION 2: Number of features retained
    # ============================================================================
    st.markdown("---")
    st.markdown("### Question 2: Number of features retained")
    
    st.write(f"We retained **{best_k} variables:**")
    for i, feature in enumerate(best_overall['features'], 1):
        st.write(f"{i}. `{feature}`")

    # ============================================================================
    # QUESTION 3: Why adjusted R²
    # ============================================================================
    st.markdown("---")
    st.markdown("### Question 3: Why use adjusted R²?")
    
    st.write("""
    The **adjusted R²** is preferable to the simple R² for comparing models with different numbers of predictors because:
    
    - R² **always** increases with the addition of variables, even if they add nothing
    - Adjusted R² **penalizes** the addition of non-significant variables
    - It only increases if the new variable **truly** improves the model
    """)
    
    st.latex(r"R^2_{adjusted} = 1 - \frac{(1 - R^2)(n - 1)}{n - p - 1}")
    st.write("where *n* = number of observations and *p* = number of predictors")

    # ============================================================================
    # QUESTION 4: Model coefficients
    # ============================================================================
    st.markdown("---")
    st.markdown("### Question 4: Coefficients of the selected model")
    
    X_best = prostate[list(best_overall['features'])]
    y = prostate[target]
    model = best_overall['model']

    st.write(f"**Intercept (β₀)**: {model.intercept_:.4f}")
    st.caption(f"Interpretation: When all variables are 0, log(psa) ≈ {model.intercept_:.4f}")

    st.write("**Predictor coefficients:**")
    
    coef_data = []
    for i, feature in enumerate(best_overall['features']):
        coef = model.coef_[i]
        impact = "Positive" if coef > 0 else "Negative"
        interpretation = f"A 1-unit increase in {feature} leads to a {coef:.4f} change in log(psa)"
        
        coef_data.append({
            'Variable': feature,
            'Coefficient (β)': f"{coef:.4f}",
            'Impact': impact,
            'Interpretation': interpretation
        })
    
    st.dataframe(pd.DataFrame(coef_data), use_container_width=True)

    st.metric("Model R²", f"{best_overall['r2']:.4f}")
    st.caption(f"The model explains **{best_overall['r2']*100:.2f}%** of the variability in log(psa)")

    # ============================================================================
    # QUESTION 5: Hypothesis tests
    # ============================================================================
    st.markdown("---")
    st.markdown("### Question 5: Hypothesis tests (H₀: β = 0)")
    
    st.write("Significance test for each coefficient:")

    # Calculate necessary statistics
    y_pred = model.predict(X_best)
    residuals = y - y_pred
    RSS = np.sum(residuals**2)
    MSE = RSS / (n - best_k - 1)

    # Variance-covariance matrix
    X_with_intercept = np.column_stack([np.ones(n), X_best])
    var_covar = MSE * np.linalg.inv(X_with_intercept.T @ X_with_intercept)

    test_results = []
    for i, feature in enumerate(best_overall['features']):
        coef = model.coef_[i]
        se = np.sqrt(var_covar[i+1, i+1])
        t_stat = coef / se
        p_value = 2 * (1 - stats.t.cdf(abs(t_stat), n - best_k - 1))
        
        if p_value < 0.05:
            conclusion = "Significant (p < 0.05)"
            detail = f"{feature} has a significant impact on lpsa"
        else:
            conclusion = "Not significant (p >= 0.05)"
            detail = f"{feature} has no significant impact on lpsa"
        
        test_results.append({
            'Variable': feature,
            'Coefficient': f"{coef:.4f}",
            'Std Error': f"{se:.4f}",
            't-statistic': f"{t_stat:.4f}",
            'p-value': f"{p_value:.4f}",
            'Conclusion': conclusion
        })
    
    df_tests = pd.DataFrame(test_results)
    st.dataframe(df_tests, use_container_width=True)
    
    # Display details
    with st.expander("Detailed interpretation"):
        for i, feature in enumerate(best_overall['features']):
            coef = model.coef_[i]
            se = np.sqrt(var_covar[i+1, i+1])
            p_value = test_results[i]['p-value']
            
            if float(p_value) < 0.05:
                st.success(f"**{feature}**: Significant impact on PSA level")
            else:
                st.warning(f"**{feature}**: No significant impact on PSA level")

    # ============================================================================
    # QUESTION 6: Prediction
    # ============================================================================
    st.markdown("---")
    st.markdown("### Question 6: Prediction for a new patient")
    
    st.write("**Patient values:**")
    
    # Given values
    vol_new = 7.2
    wht_new = 22
    age_new = 67
    bh_new = 1.5
    pc_new = 0.26

    # Logarithmic transformation
    lvol_new = np.log(vol_new)
    lwht_new = np.log(wht_new)
    lbh_new = np.log(bh_new)
    lpc_new = np.log(pc_new)

    patient_data = {
        'Variable': ['vol', 'wht', 'age', 'bh', 'pc'],
        'Original value': [vol_new, wht_new, age_new, bh_new, pc_new],
        'Transformed value': [
            f"lvol = {lvol_new:.4f}",
            f"lwht = {lwht_new:.4f}",
            f"age = {age_new}",
            f"lbh = {lbh_new:.4f}",
            f"lpc = {lpc_new:.4f}"
        ]
    }
    st.dataframe(pd.DataFrame(patient_data), use_container_width=True)

    # Create prediction vector
    new_data = {}
    if 'lvol' in best_overall['features']:
        new_data['lvol'] = lvol_new
    if 'lwht' in best_overall['features']:
        new_data['lwht'] = lwht_new
    if 'age' in best_overall['features']:
        new_data['age'] = age_new
    if 'lbh' in best_overall['features']:
        new_data['lbh'] = lbh_new
    if 'lpc' in best_overall['features']:
        new_data['lpc'] = lpc_new

    X_new = pd.DataFrame([new_data])

    # Prediction
    lpsa_pred = model.predict(X_new)[0]
    psa_pred = np.exp(lpsa_pred)

    st.markdown("### Prediction result")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Predicted log(PSA)", f"{lpsa_pred:.4f}")
    with col2:
        st.metric("Predicted PSA", f"{psa_pred:.2f}")
    
    st.info(f"**Interpretation:** For this patient, the predicted PSA level is approximately **{psa_pred:.2f}**")
    
    st.markdown("---")
    st.success("Multiple linear regression analysis completed!")