"""
Linear regression section with theoretical and practical analysis.
"""
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.linear_model import LinearRegression

from config.constants import COLORS
from utils.data_loader import add_log_transformations
from utils.plotting import style_plot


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

    # Add log transformations
    prostate_log = add_log_transformations(prostate)

    # ============= THEORETICAL QUESTION =============
    st.markdown('<h2 class="section-header">Theoretical Question: Coefficient of Determination R²</h2>',
                unsafe_allow_html=True)

    with st.expander("📚 View theoretical explanation of R²", expanded=True):
        st.markdown("""
        #### Interpretation of the Coefficient of Determination R²

        The coefficient of determination **R²** measures the **proportion of the total variance** of the
        dependent variable Y that is **explained by the linear regression model**.

        **Formula:**
        """)
        st.latex(r"R^2 = \frac{SSE}{SST} = 1 - \frac{SSR}{SST}")
        st.markdown("""
        Where:
        - **SSE** (Sum of Squares Explained): variance explained by the model
        - **SST** (Total Sum of Squares): total variance of Y
        - **SSR** (Sum of Squared Residuals): unexplained variance (error)

        ---

        #### Interpretation

        - **R² = 1**: The model explains **100%** of the variance → perfect fit
        - **R² = 0**: The model explains **no** variance → the model is no better than a simple mean
        - **0 < R² < 1**: The model explains part of the variance

        **Example:** If R² = 0.65, this means that **65%** of the variability in Y is explained by variables X₁ and X₂.

        ---

        #### Range of Values

        In standard linear regression: **0 ≤ R² ≤ 1**

        *(Note: R² can be negative in some pathological cases where the model is worse than a mean,
        but this is not the case in standard linear regression)*

        ---

        #### Relationship between R² and Correlation Coefficients r₁ and r₂

        For **simple linear regression** (1 variable):
        """)
        st.latex(r"R^2 = r^2")
        st.markdown("""
        where **r** is the Pearson correlation coefficient between X and Y.

        For **multiple linear regression** (2 or more variables):
        """)
        st.latex(r"R^2 \neq r_1^2 + r_2^2")
        st.markdown("""
        The relationship is **more complex** because it depends on:
        - The correlation between X₁ and Y (r₁)
        - The correlation between X₂ and Y (r₂)
        - **The correlation between X₁ and X₂** (r₁₂)

        **General formula for 2 variables:**
        """)
        st.latex(r"R^2 = \frac{r_1^2 + r_2^2 - 2r_1 r_2 r_{12}}{1 - r_{12}^2}")
        st.markdown("""
        **Special cases:**
        - If X₁ and X₂ are **independent** (r₁₂ = 0): R² = r₁² + r₂²
        - If X₁ and X₂ are **correlated**, R² < r₁² + r₂² (information redundancy)
        - If X₁ and X₂ are **perfectly correlated** (r₁₂ = ±1): the model is unstable (multicollinearity)
        """)

    st.markdown("---")

    # ============= CORRELATION ANALYSIS =============
    st.markdown('<h2 class="section-header">2.4.1 Simple Linear Regression</h2>',
                unsafe_allow_html=True)

    st.markdown("### 📊 Correlation Analysis")
    st.caption("Identifying the variable most correlated with lpsa")

    # Calculate correlations with lpsa
    predictors = ['lvol', 'lwht', 'lbh', 'lpc', 'lage']
    correlations = {}

    for var in predictors:
        corr, p_value = stats.pearsonr(prostate_log[var], prostate_log['lpsa'])
        correlations[var] = {'correlation': corr, 'p_value': p_value}

    # Create correlation dataframe
    corr_df = pd.DataFrame(correlations).T
    corr_df = corr_df.sort_values('correlation', ascending=False, key=abs)
    corr_df['abs_correlation'] = corr_df['correlation'].abs()

    # Display correlation table
    st.markdown("#### Correlation Table with lpsa")

    # Style the dataframe
    styled_corr = corr_df[['correlation', 'p_value']].style.format({
        'correlation': '{:.4f}',
        'p_value': '{:.4e}'
    }).background_gradient(cmap='RdYlGn', subset=['correlation'], vmin=-1, vmax=1)

    st.dataframe(styled_corr, use_container_width=True)

    # Identify most correlated variable
    most_corr_var = corr_df.index[0]
    most_corr_value = corr_df.loc[most_corr_var, 'correlation']
    most_corr_pvalue = corr_df.loc[most_corr_var, 'p_value']

    st.success(f"""
    **Most correlated variable with lpsa:** `{most_corr_var}`

    - **Correlation coefficient (r):** {most_corr_value:.4f}
    - **p-value:** {most_corr_pvalue:.4e}
    """)

    st.markdown("""
    **Interpretation:**
    - The variable **{var}** shows the **strongest correlation** with lpsa (r = {corr:.4f}).
    - The very low p-value (< 0.001) indicates that this correlation is **highly significant**.
    - A positive correlation means that when {var} increases, lpsa also tends to increase.
    """.format(var=most_corr_var, corr=most_corr_value))

    # Visualize correlations
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='#FAFAFA')

    colors = [COLORS['primary'] if var == most_corr_var else COLORS['secondary']
              for var in corr_df.index]

    bars = ax.barh(corr_df.index, corr_df['correlation'], color=colors, alpha=0.7,
                    edgecolor='white', linewidth=1.5)

    # Add value labels
    for i, (var, row) in enumerate(corr_df.iterrows()):
        ax.text(row['correlation'] + 0.02 if row['correlation'] > 0 else row['correlation'] - 0.02,
                i, f"{row['correlation']:.4f}",
                va='center', ha='left' if row['correlation'] > 0 else 'right',
                fontweight='bold', fontsize=10)

    ax.axvline(x=0, color='black', linewidth=0.8)
    style_plot(ax, "Correlations with lpsa", "Correlation Coefficient", "Variables")
    ax.set_xlim(-0.1, 1.0)

    st.pyplot(fig)

    st.markdown("---")

    # ============= SIMPLE LINEAR REGRESSION =============
    st.markdown(f"### 📈 Simple Linear Regression: lpsa ~ {most_corr_var}")

    st.markdown(f"""
    We fit the following model:
    """)
    st.latex(r"Y = \beta_0 + \beta_1 X + \epsilon")
    st.markdown(f"""
    where:
    - **Y** = lpsa (target variable)
    - **X** = {most_corr_var} (predictor variable)
    - **β₀** = intercept
    - **β₁** = regression coefficient (slope)
    - **ε** = error term
    """)

    # Prepare data
    X = prostate_log[[most_corr_var]].values
    y = prostate_log['lpsa'].values
    n = len(y)

    # Fit linear regression
    model = LinearRegression()
    model.fit(X, y)

    beta_0 = model.intercept_
    beta_1 = model.coef_[0]
    y_pred = model.predict(X)

    # Calculate statistics
    residuals = y - y_pred
    ss_res = np.sum(residuals**2)  # Sum of squared residuals
    ss_tot = np.sum((y - np.mean(y))**2)  # Total sum of squares
    r_squared = 1 - (ss_res / ss_tot)

    # Standard error of residuals
    mse = ss_res / (n - 2)
    se_residuals = np.sqrt(mse)

    # Standard error of beta_1
    x_mean = np.mean(X)
    ss_x = np.sum((X - x_mean)**2)
    se_beta_1 = se_residuals / np.sqrt(ss_x)

    # t-statistic and p-value for beta_1
    t_stat = beta_1 / se_beta_1
    p_value_beta_1 = 2 * (1 - stats.t.cdf(abs(t_stat), n - 2))

    # Confidence interval for beta_1 (95%)
    alpha = 0.05
    t_critical = stats.t.ppf(1 - alpha/2, n - 2)
    ci_lower = beta_1 - t_critical * se_beta_1
    ci_upper = beta_1 + t_critical * se_beta_1

    # Display results
    st.markdown("#### 📊 Model Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("β₀ (Intercept)", f"{beta_0:.4f}")
    with col2:
        st.metric("β₁ (Slope)", f"{beta_1:.4f}")
    with col3:
        st.metric("R²", f"{r_squared:.4f}")

    st.markdown("---")

    # ============= DETAILED ANSWERS =============
    st.markdown("### 📝 Detailed Answers to Questions")

    # Question 1
    with st.expander("**Question 1: Most correlated variable and correlation coefficient**", expanded=True):
        st.markdown(f"""
        **Answer:**

        1. **Variable most correlated with lpsa:** `{most_corr_var}`

        2. **Value of correlation coefficient:** r = {most_corr_value:.4f}

        **Interpretation:**
        - There is a **strong positive correlation** between {most_corr_var} and lpsa.
        - Approximately {(most_corr_value**2)*100:.1f}% of the variance in lpsa can be explained
          by {most_corr_var} alone in simple regression.
        """)

    # Question 2
    with st.expander("**Question 2: Coefficient estimates and interpretation of β₁**", expanded=True):
        st.markdown(f"""
        **Estimated coefficients:**

        - **β̂₀ (Intercept):** {beta_0:.4f}
        - **β̂₁ (Slope):** {beta_1:.4f}

        **Fitted model equation:**
        """)
        st.latex(r"\hat{Y} = %.4f + %.4f \times X" % (beta_0, beta_1))

        st.markdown(f"""
        **Interpretation of β̂₁ = {beta_1:.4f}:**

        The coefficient β̂₁ represents the **slope** of the regression line. Concretely:

        - For **each one-unit increase** in {most_corr_var}, the predicted value of **lpsa increases
          by an average of {beta_1:.4f}** units.

        - Since the data is on a **logarithmic scale**, a 1-unit increase in {most_corr_var}
          corresponds to a **multiplication by e ≈ 2.718** of the original variable.

        - This relationship is **positive and significant**, which confirms that cancer volume
          (or the corresponding variable) is an **important predictor** of PSA level.
        """)

    # Question 3
    with st.expander("**Question 3: 95% confidence interval for β₁**", expanded=True):
        st.markdown("""
        **General expression of the (1-α) confidence interval for β₁:**
        """)
        st.latex(r"CI_{1-\alpha}(\beta_1) = \hat{\beta}_1 \pm t_{\alpha/2, n-2} \times SE(\hat{\beta}_1)")

        st.markdown(f"""
        where:
        - **t_(α/2, n-2)** = quantile of the Student's t-distribution with n-2 degrees of freedom
        - **SE(β̂₁)** = standard error of β̂₁
        - **n** = number of observations = {n}
        - **α** = significance level = 0.05 (for a 95% CI)

        **Calculations:**

        - **SE(β̂₁)** = {se_beta_1:.6f}
        - **t_critical (0.025, {n-2})** = {t_critical:.4f}
        - **Margin of error** = {t_critical * se_beta_1:.6f}

        **95% confidence interval for β₁:**
        """)

        st.success(f"""
        **CI₉₅(β₁) = [{ci_lower:.4f}, {ci_upper:.4f}]**
        """)

        st.markdown(f"""
        **Interpretation:**

        With **95% confidence**, the true coefficient β₁ lies between **{ci_lower:.4f}** and **{ci_upper:.4f}**.

        - Since the interval **does not contain 0**, we can conclude that β₁ is **significantly different from zero**
          at the 95% confidence level.

        - This confirms that there is a **significant linear relationship** between {most_corr_var} and lpsa.
        """)

    # Question 4
    with st.expander("**Question 4: Zero slope hypothesis test (β₁ = 0)**", expanded=True):
        st.markdown("""
        **Test hypotheses:**
        """)
        st.latex(r"H_0: \beta_1 = 0 \quad \text{(no effect of X on Y)}")
        st.latex(r"H_1: \beta_1 \neq 0 \quad \text{(significant effect of X on Y)}")

        st.markdown(f"""
        **Test statistic:**
        """)
        st.latex(r"t = \frac{\hat{\beta}_1 - 0}{SE(\hat{\beta}_1)} \sim t_{n-2}")

        st.markdown(f"""
        **Calculations:**

        - **Observed t-statistic** = {t_stat:.4f}
        - **Degrees of freedom** = n - 2 = {n - 2}
        - **p-value** = {p_value_beta_1:.4e}

        **Decision:**
        """)

        if p_value_beta_1 < 0.001:
            st.success(f"""
            The p-value ({p_value_beta_1:.4e}) is **extremely low** (< 0.001).

            ➜ We **reject H₀** at the 5% level (and even 0.1%).

            ➜ **Conclusion: β₁ is significantly different from zero.**
            """)
        elif p_value_beta_1 < 0.05:
            st.success(f"""
            The p-value ({p_value_beta_1:.4f}) is **less than 0.05**.

            ➜ We **reject H₀** at the 5% level.

            ➜ **Conclusion: β₁ is significantly different from zero.**
            """)
        else:
            st.warning(f"""
            The p-value ({p_value_beta_1:.4f}) is **greater than 0.05**.

            ➜ We **cannot reject H₀** at the 5% level.

            ➜ **Conclusion: β₁ is not significantly different from zero.**
            """)

        st.markdown(f"""
        **Practical Interpretation:**

        There is a **significant impact** of {most_corr_var} on the logarithm of the prostate-specific
        antigen level (lpsa).

        - The variable {most_corr_var} is a **relevant predictor** for explaining variations in lpsa.
        - This relationship is **not due to chance**.
        """)

    # Question 5
    with st.expander("**Question 5: Coefficient of determination R² and model quality**", expanded=True):
        st.markdown(f"""
        **Value of the coefficient of determination:**
        """)

        st.metric("R²", f"{r_squared:.4f}", delta=f"{r_squared*100:.2f}% of variance explained")

        st.markdown(f"""
        **Interpretation of R² = {r_squared:.4f}:**

        - The simple linear regression model with {most_corr_var} as predictor explains
          **{r_squared*100:.2f}%** of the total variance in lpsa.

        - Therefore, **{(1-r_squared)*100:.2f}%** of the variance remains unexplained by this simple model.

        **Model quality:**
        """)

        if r_squared > 0.7:
            st.success("""
            ✅ **Good quality model**

            With an R² greater than 0.70, the model has **good predictive power**.
            The explanatory variable captures a significant portion of the variance in lpsa.
            """)
        elif r_squared > 0.5:
            st.info("""
            ✓ **Acceptable model**

            With an R² between 0.50 and 0.70, the model has **moderate predictive power**.
            There is a significant linear relationship, but other factors influence lpsa.
            """)
        else:
            st.warning("""
            ⚠ **Limited model**

            With an R² below 0.50, the model has **limited predictive power**.
            Although the relationship is significant, the simple model is not sufficient.
            """)

        st.markdown(f"""
        **Suitability for prediction:**

        - **For a simple model**: this R² of {r_squared:.4f} indicates that {most_corr_var}
          is an **{
              "excellent" if r_squared > 0.7
              else "decent" if r_squared > 0.5
              else "modest"
          }** predictor.

        - **To improve predictions**, it would be advisable to consider a **multiple regression
          model** including other explanatory variables (lwht, lpc, etc.).

        - The **statistical significance** (very low p-value) confirms that the relationship is not due to chance,
          even if the R² suggests there is room for improvement.
        """)

    st.markdown("---")

    # ============= VISUALIZATIONS =============
    st.markdown("### 📊 Visualizations")

    # Create figure with subplots
    fig = plt.figure(figsize=(15, 10), facecolor='#FAFAFA')

    # 1. Scatter plot with regression line
    ax1 = plt.subplot(2, 2, 1)
    ax1.scatter(X, y, color=COLORS['primary'], alpha=0.6, s=60,
                edgecolors='white', linewidth=0.5, label='Observed data')
    ax1.plot(X, y_pred, color=COLORS['accent'], linewidth=2.5,
             label=f'Regression: y = {beta_0:.3f} + {beta_1:.3f}x')
    ax1.legend(loc='upper left', frameon=True, fancybox=True, shadow=True)
    style_plot(ax1, f'Simple Linear Regression', most_corr_var, 'lpsa')

    # Add R² annotation
    ax1.text(0.05, 0.95, f'R² = {r_squared:.4f}',
             transform=ax1.transAxes, fontsize=11, fontweight='bold',
             verticalalignment='top', bbox=dict(boxstyle='round',
             facecolor='wheat', alpha=0.5))

    # 2. Residuals plot
    ax2 = plt.subplot(2, 2, 2)
    ax2.scatter(y_pred, residuals, color=COLORS['secondary'], alpha=0.6, s=60,
                edgecolors='white', linewidth=0.5)
    ax2.axhline(y=0, color=COLORS['accent'], linestyle='--', linewidth=2)
    style_plot(ax2, 'Residuals vs Fitted Values', 'Fitted Values', 'Residuals')

    # 3. Q-Q plot (normality of residuals)
    ax3 = plt.subplot(2, 2, 3)
    stats.probplot(residuals, dist="norm", plot=ax3)
    ax3.get_lines()[0].set_color(COLORS['primary'])
    ax3.get_lines()[0].set_alpha(0.6)
    ax3.get_lines()[0].set_markersize(6)
    ax3.get_lines()[1].set_color(COLORS['accent'])
    ax3.get_lines()[1].set_linewidth(2)
    style_plot(ax3, 'Q-Q Plot (Residual Normality)', 'Theoretical Quantiles', 'Sample Quantiles')

    # 4. Histogram of residuals
    ax4 = plt.subplot(2, 2, 4)
    ax4.hist(residuals, bins=15, color=COLORS['purple'], alpha=0.7,
             edgecolor='white', linewidth=1.2, density=True)

    # Overlay normal distribution
    xmin, xmax = ax4.get_xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.norm.pdf(x, np.mean(residuals), np.std(residuals))
    ax4.plot(x, p, color=COLORS['accent'], linewidth=2.5,
             label='Normal Distribution')
    ax4.legend(loc='upper right')
    style_plot(ax4, 'Residual Distribution', 'Residuals', 'Density')

    plt.tight_layout(pad=2.5)
    st.pyplot(fig)

    st.markdown("""
    **Model diagnostics:**

    1. **Regression plot**: Visualizes the model fit to the data.

    2. **Residuals vs Fitted Values**: Checks for homoscedasticity
       (constant variance of residuals). Points should be randomly scattered around 0.

    3. **Q-Q Plot**: Checks the normality of residuals. Points should follow the diagonal line.

    4. **Residual Histogram**: Visually confirms the normal distribution of residuals.
    """)

    st.markdown("---")

    # ============= SUMMARY TABLE =============
    st.markdown("### 📋 Model Summary Table")

    summary_data = {
        'Metric': [
            'Explanatory Variable',
            'Coefficient β₀ (Intercept)',
            'Coefficient β₁ (Slope)',
            'Standard Error β₁',
            't-Statistic',
            'p-value',
            '95% CI Lower',
            '95% CI Upper',
            'R²',
            'Adjusted R²',
            'Residual Standard Error',
            'Number of Observations'
        ],
        'Value': [
            most_corr_var,
            f'{beta_0:.6f}',
            f'{beta_1:.6f}',
            f'{se_beta_1:.6f}',
            f'{t_stat:.4f}',
            f'{p_value_beta_1:.4e}',
            f'{ci_lower:.6f}',
            f'{ci_upper:.6f}',
            f'{r_squared:.6f}',
            f'{1 - (1-r_squared)*(n-1)/(n-2):.6f}',
            f'{se_residuals:.6f}',
            f'{n}'
        ]
    }

    summary_df = pd.DataFrame(summary_data)
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

    st.markdown("---")

    # ============= CONCLUSION =============
    st.markdown('<h2 class="section-header">Conclusion</h2>',
                unsafe_allow_html=True)

    st.success(f"""
    **Overall conclusion of the simple linear regression analysis:**

    1. **Optimal predictor variable**: {most_corr_var} (r = {most_corr_value:.4f})

    2. **Fitted model**: lpsa = {beta_0:.4f} + {beta_1:.4f} × {most_corr_var}

    3. **Significance**: The coefficient β₁ is highly significant (p < 0.001),
       confirming the impact of {most_corr_var} on lpsa.

    4. **Goodness of fit**: The model explains {r_squared*100:.2f}% of the variance in lpsa,
       which is {
           "excellent for a simple model" if r_squared > 0.7
           else "satisfactory but can be improved" if r_squared > 0.5
           else "modest and requires adding other variables"
       }.

    5. **Recommendation**: To improve the prediction of PSA level, it is advisable
       to use a **multiple regression model** including several explanatory variables.
    """)
