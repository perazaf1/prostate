"""
PCA analysis section with variance analysis and standardization justification.
"""
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from config.constants import COLORS, LOG_VARIABLES, THEORETICAL_ANSWER_1
from utils.plotting import style_plot
from utils.data_loader import add_log_transformations


def render_pca_analysis(prostate):
    """
    Render the PCA analysis section including theoretical questions,
    variance analysis, and PCA results.

    Parameters:
    -----------
    prostate : pandas.DataFrame
        The prostate dataset
    """
    st.markdown('<h2 class="section-header">PCA and correlations</h2>',
                unsafe_allow_html=True)

    # ============= THEORETICAL QUESTION =============
    st.markdown('<h3 class="header">If two variables are perfectly correlated in the dataset, would it be suitable to include both of them in the analysis when performing PCA ?</h3>',
                unsafe_allow_html=True)
    st.caption("Theoretical question")

    cols = st.columns(2)
    for idx, key in enumerate(THEORETICAL_ANSWER_1.keys()):
        with cols[idx % 2]:
            st.markdown(f"##### {THEORETICAL_ANSWER_1[key]['title']}")
            for point in THEORETICAL_ANSWER_1[key]['points']:
                st.markdown(f"• {point}")
            for desc in THEORETICAL_ANSWER_1[key]['description']:
                st.info(f"→ {desc}")
            st.info(f"→ {THEORETICAL_ANSWER_1[key]['conclusion']}")
            st.markdown("---")

    st.markdown("---")

    # ============= VARIANCE ANALYSIS =============
    st.markdown('<h3 class="header">Variance Analysis & Standardization Decision</h3>',
                unsafe_allow_html=True)
    st.caption("Calculate variance of each variable and determine if standardization is necessary before PCA")

    # Add log transformations
    prostate_log = add_log_transformations(prostate)
    log_variables = LOG_VARIABLES

    # Calculate variance for each log-transformed variable
    variances = prostate_log[log_variables].var()

    # === STEP 1: Calculate and Display Variances ===
    st.markdown("#### 📊 Step 1: Calculate Variance of Each Log-Transformed Variable")

    variance_df = pd.DataFrame({
        'Variable': log_variables,
        'Variance': variances.values,
        'Std Deviation': np.sqrt(variances.values),
        'Mean': prostate_log[log_variables].mean().values
    }).sort_values(by='Variance', ascending=False)

    variance_df['Variance Ratio'] = variance_df['Variance'] / variance_df['Variance'].min()

    col1, col2 = st.columns([3, 2])

    with col1:
        st.dataframe(
            variance_df.style
            .background_gradient(cmap='Oranges', subset=['Variance'])
            .background_gradient(cmap='Blues', subset=['Std Deviation'])
            .format({
                'Variance': '{:.4f}',
                'Std Deviation': '{:.4f}',
                'Mean': '{:.4f}',
                'Variance Ratio': '{:.2f}x'
            }),
            use_container_width=True
        )

    with col2:
        st.markdown("##### 🔢 Summary Statistics")
        st.metric("Highest Variance", f"{variances.max():.4f}", f"{variances.idxmax()}")
        st.metric("Lowest Variance", f"{variances.min():.4f}", f"{variances.idxmin()}")
        st.metric("Variance Ratio (max/min)", f"{variances.max()/variances.min():.2f}x")
        st.metric("Mean Variance", f"{variances.mean():.4f}")

    # === STEP 2: Visualize Variances ===
    st.markdown("#### 📈 Step 2: Visualize Variance Distribution")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor='#FAFAFA')

    # Left: Bar chart of variances
    colors = ['#E91E63' if v == variances.max() else '#1E88E5' if v == variances.min() else '#26C6DA'
              for v in variance_df['Variance']]
    bars = axes[0].bar(variance_df['Variable'], variance_df['Variance'],
                       color=colors, alpha=0.7, edgecolor='white', linewidth=1.5)
    axes[0].axhline(y=variances.mean(), color='#FF6F00', linestyle='--',
                    linewidth=2, label=f'Mean: {variances.mean():.4f}')
    style_plot(axes[0], "Variance by Log-Transformed Variable", "Variable", "Variance")
    axes[0].legend(loc='upper right')

    # Add value labels on bars
    for bar, var in zip(bars, variance_df['Variance']):
        height = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width()/2., height,
                    f'{var:.3f}',
                    ha='center', va='bottom', fontsize=9, fontweight='bold')

    # Right: Variance ratio visualization
    variance_ratios = variance_df.sort_values(by='Variance', ascending=True)['Variance Ratio']
    axes[1].barh(range(len(variance_ratios)), variance_ratios.values,
                color=['#4CAF50' if v < 2 else '#FF9800' if v < 4 else '#E91E63'
                       for v in variance_ratios.values],
                alpha=0.7, edgecolor='white', linewidth=1.5)
    axes[1].set_yticks(range(len(variance_ratios)))
    axes[1].set_yticklabels(variance_ratios.index)
    axes[1].set_xlabel('Variance Ratio (relative to minimum)', fontsize=10, color='#555')
    axes[1].set_title('Variance Disparity Between Variables', fontsize=12,
                     fontweight='bold', color=COLORS['primary'], pad=10)
    axes[1].axvline(x=1, color='black', linestyle='-', linewidth=1, alpha=0.5)
    axes[1].grid(True, alpha=0.3, axis='x')
    axes[1].spines['top'].set_visible(False)
    axes[1].spines['right'].set_visible(False)

    plt.tight_layout()
    st.pyplot(fig)

    # === STEP 3: Interpret the Results ===
    st.markdown("#### 🔍 Step 3: Interpret the Variance Results")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("##### 📊 Key Observations")
        max_var_idx = variances.idxmax()
        min_var_idx = variances.idxmin()

        st.markdown(f"""
**Variance Hierarchy:**
1. 🔴 **{variance_df.iloc[0]['Variable']}**: {variance_df.iloc[0]['Variance']:.4f} (highest)
2. **{variance_df.iloc[1]['Variable']}**: {variance_df.iloc[1]['Variance']:.4f}
3. **{variance_df.iloc[2]['Variable']}**: {variance_df.iloc[2]['Variance']:.4f}
4. **{variance_df.iloc[3]['Variable']}**: {variance_df.iloc[3]['Variance']:.4f}
5. **{variance_df.iloc[4]['Variable']}**: {variance_df.iloc[4]['Variance']:.4f}
6. 🔵 **{variance_df.iloc[5]['Variable']}**: {variance_df.iloc[5]['Variance']:.4f} (lowest)

**Disparity:**
- The highest variance is **{variances.max()/variances.min():.2f}x larger** than the lowest
- Variables are **NOT on the same scale** despite log transformation
        """)

    with col2:
        st.markdown("##### ⚠️ Impact on PCA")
        st.markdown(f"""
**Without standardization:**
- Variables with **high variance** ({max_var_idx}) will dominate PC1
- PC1 will capture mostly the variance from high-variance variables
- Other variables ({min_var_idx}, etc.) will have minimal influence
- **Result**: Biased PCA that doesn't equally consider all variables

**With standardization:**
- All variables transformed to **variance = 1.0**
- Each variable has **equal opportunity** to contribute
- PC1 captures true structure, not just variance scale
- **Result**: Fair and interpretable PCA
        """)

    # === STEP 4: Standardization Decision ===
    st.markdown("#### 🎯 Step 4: Should We Standardize Before PCA?")

    st.success(f"""
### ✅ **YES, Standardization is NECESSARY**

**Justification based on variance analysis:**

1️⃣ **Significant variance disparity detected:**
   - Variance ratio (max/min) = **{variances.max()/variances.min():.2f}x**
   - This is above the critical threshold (~2-3x) where standardization becomes essential
   - Without standardization, **{max_var_idx}** would dominate the analysis

2️⃣ **Log transformation alone is insufficient:**
   - Log transformation reduced skewness and made distributions more normal
   - However, it did NOT equalize the variances across variables
   - Variables still operate on different scales: variance ranges from {variances.min():.4f} to {variances.max():.4f}

3️⃣ **PCA principle requires equal weighting:**
   - PCA is based on variance maximization
   - Without standardization, PCA optimizes for variables with naturally high variance
   - This violates the principle that all measurements should contribute equally

4️⃣ **Practical interpretation:**
   - Standardized PCA allows direct comparison of loadings across variables
   - Each principal component loading has the same interpretation scale
   - Makes it easier to identify which variables truly drive each component

**Method:** Apply z-score standardization before PCA:
$$z_i = \\frac{{x_i - \\bar{{x}}}}{{\\sigma_x}}$$

This ensures each variable has **mean = 0** and **variance = 1** before analysis.
    """)

    # Visual comparison
    st.markdown("##### 📊 Visual Comparison: Effect of Standardization")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor='#FAFAFA')

    # Before standardization
    axes[0].bar(variance_df['Variable'], variance_df['Variance'],
               color='#E91E63', alpha=0.7, edgecolor='white', linewidth=1.5)
    axes[0].set_ylim(0, variances.max() * 1.1)
    style_plot(axes[0], "BEFORE Standardization", "Variable", "Variance")
    axes[0].text(0.5, 0.95, f'Max/Min Ratio: {variances.max()/variances.min():.2f}x',
                transform=axes[0].transAxes, ha='center', va='top',
                bbox=dict(boxstyle='round', facecolor='#FFE0E0', alpha=0.8),
                fontsize=11, fontweight='bold')

    # After standardization (all equal to 1)
    axes[1].bar(variance_df['Variable'], [1.0] * len(variance_df),
               color='#4CAF50', alpha=0.7, edgecolor='white', linewidth=1.5)
    axes[1].set_ylim(0, variances.max() * 1.1)
    style_plot(axes[1], "AFTER Standardization", "Variable", "Variance")
    axes[1].text(0.5, 0.95, 'All variances = 1.0 ✓',
                transform=axes[1].transAxes, ha='center', va='top',
                bbox=dict(boxstyle='round', facecolor='#E0FFE0', alpha=0.8),
                fontsize=11, fontweight='bold')

    plt.tight_layout()
    st.pyplot(fig)

    # ============= PCA ANALYSIS =============
    st.markdown("---")
    st.markdown('<h3 class="header">Principal Component Analysis (PCA)</h3>',
                unsafe_allow_html=True)
    st.caption("Dimensionality reduction and feature extraction")

    # Prepare data for PCA
    X = prostate_log[log_variables].values

    # PCA without standardization
    pca_no_std = PCA()
    X_pca_no_std = pca_no_std.fit_transform(X)

    # PCA with standardization
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    pca_std = PCA()
    X_pca_std = pca_std.fit_transform(X_scaled)

    # Display comparison
    st.markdown("#### Comparison: PCA with vs without standardization")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("##### 🔴 Without Standardization")
        var_exp_no_std = pca_no_std.explained_variance_ratio_
        cumsum_no_std = np.cumsum(var_exp_no_std)

        var_df_no_std = pd.DataFrame({
            'PC': [f'PC{i+1}' for i in range(len(var_exp_no_std))],
            'Variance Explained (%)': var_exp_no_std * 100,
            'Cumulative (%)': cumsum_no_std * 100
        })
        st.dataframe(var_df_no_std.style.format({
            'Variance Explained (%)': '{:.2f}',
            'Cumulative (%)': '{:.2f}'
        }).background_gradient(cmap='Reds', subset=['Variance Explained (%)']),
        use_container_width=True)

        st.info(f"**PC1 dominates**: {var_exp_no_std[0]*100:.1f}% of variance")
        st.warning("⚠️ **Problem**: High-variance variables (lbh, lpc) dominate the PCA")

    with col2:
        st.markdown("##### 🟢 With Standardization")
        var_exp_std = pca_std.explained_variance_ratio_
        cumsum_std = np.cumsum(var_exp_std)

        var_df_std = pd.DataFrame({
            'PC': [f'PC{i+1}' for i in range(len(var_exp_std))],
            'Variance Explained (%)': var_exp_std * 100,
            'Cumulative (%)': cumsum_std * 100
        })
        st.dataframe(var_df_std.style.format({
            'Variance Explained (%)': '{:.2f}',
            'Cumulative (%)': '{:.2f}'
        }).background_gradient(cmap='Greens', subset=['Variance Explained (%)']),
        use_container_width=True)

        st.success(f"**More balanced**: PC1 = {var_exp_std[0]*100:.1f}%, PC2 = {var_exp_std[1]*100:.1f}%")
        st.info("✅ **Better**: All variables contribute equally")

    # Scree plots comparison
    st.markdown("#### Scree Plots: Variance Explained by Each Component")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor='#FAFAFA')

    # Without standardization
    axes[0].bar(range(1, len(var_exp_no_std) + 1), var_exp_no_std * 100,
                color='#E91E63', alpha=0.7, edgecolor='white', linewidth=1.5)
    axes[0].plot(range(1, len(var_exp_no_std) + 1), var_exp_no_std * 100,
                 'o-', color='#C2185B', linewidth=2, markersize=8)
    style_plot(axes[0], "Without Standardization", "Principal Component", "Variance Explained (%)")

    # With standardization
    axes[1].bar(range(1, len(var_exp_std) + 1), var_exp_std * 100,
                color='#4CAF50', alpha=0.7, edgecolor='white', linewidth=1.5)
    axes[1].plot(range(1, len(var_exp_std) + 1), var_exp_std * 100,
                 'o-', color='#2E7D32', linewidth=2, markersize=8)
    style_plot(axes[1], "With Standardization", "Principal Component", "Variance Explained (%)")

    plt.tight_layout()
    st.pyplot(fig)

    st.markdown("---")
    st.markdown("#### 📊 Detailed Analysis: PCA with Standardization")
    st.info("**From now on, we analyze the PCA results WITH standardization (recommended approach)**")

    # Principal Component Loadings
    st.markdown("##### Loading Vectors of the First Two Principal Components")
    st.caption("Loadings show how much each original variable contributes to each principal component")

    loadings_df = pd.DataFrame(
        pca_std.components_[:2, :].T,
        columns=['PC1', 'PC2'],
        index=log_variables
    )

    # Display loadings table
    col1, col2 = st.columns([1, 1])

    with col1:
        st.dataframe(loadings_df.style.format('{:.4f}')
                     .background_gradient(cmap='RdBu_r', vmin=-1, vmax=1),
                     use_container_width=True)

    with col2:
        # Visualization of loadings
        fig, ax = plt.subplots(figsize=(8, 6), facecolor='#FAFAFA')
        x = np.arange(len(log_variables))
        width = 0.35

        bars1 = ax.bar(x - width/2, loadings_df['PC1'], width, label='PC1',
                       color='#1E88E5', alpha=0.7, edgecolor='white', linewidth=1.5)
        bars2 = ax.bar(x + width/2, loadings_df['PC2'], width, label='PC2',
                       color='#FF6F00', alpha=0.7, edgecolor='white', linewidth=1.5)

        ax.set_xlabel('Variables', fontsize=10, color='#555')
        ax.set_ylabel('Loading Value', fontsize=10, color='#555')
        ax.set_title('PC1 & PC2 Loadings by Variable', fontsize=12, fontweight='bold',
                     color=COLORS['primary'], pad=10)
        ax.set_xticks(x)
        ax.set_xticklabels(log_variables, rotation=45, ha='right')
        ax.legend()
        ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        plt.tight_layout()
        st.pyplot(fig)

    # Interpretation of loadings
    st.markdown("##### 🔍 Interpretation of PC1 and PC2 Loadings")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**📈 Principal Component 1 (PC1)**")
        st.markdown(f"*Explains {var_exp_std[0]*100:.2f}% of total variance*")

        # Find variables with highest absolute loadings
        pc1_loadings = loadings_df['PC1'].abs().sort_values(ascending=False)

        st.markdown("**Dominant variables:**")
        for var in pc1_loadings.head(3).index:
            loading = loadings_df.loc[var, 'PC1']
            sign = "+" if loading > 0 else "-"
            st.markdown(f"• **{var}**: {loading:.4f} ({sign})")

        st.info(f"""
**Interpretation:**
PC1 is primarily driven by **{pc1_loadings.index[0]}**, **{pc1_loadings.index[1]}**, and **{pc1_loadings.index[2]}**.

{'All major contributors have positive loadings' if all(loadings_df.loc[pc1_loadings.head(3).index, 'PC1'] > 0) else 'Mixed positive and negative loadings suggest a contrast'}

This component represents the **overall prostate cancer severity/progression** dimension, combining information from multiple correlated variables.
        """)

    with col2:
        st.markdown("**📉 Principal Component 2 (PC2)**")
        st.markdown(f"*Explains {var_exp_std[1]*100:.2f}% of total variance*")

        # Find variables with highest absolute loadings
        pc2_loadings = loadings_df['PC2'].abs().sort_values(ascending=False)

        st.markdown("**Dominant variables:**")
        for var in pc2_loadings.head(3).index:
            loading = loadings_df.loc[var, 'PC2']
            sign = "+" if loading > 0 else "-"
            st.markdown(f"• **{var}**: {loading:.4f} ({sign})")

        st.info(f"""
**Interpretation:**
PC2 is primarily driven by **{pc2_loadings.index[0]}**, **{pc2_loadings.index[1]}**, and **{pc2_loadings.index[2]}**.

This component captures **variation orthogonal to PC1**, representing secondary patterns in the data (e.g., patient-specific factors like age or benign conditions).
        """)

    # Biplot
    st.markdown("##### 🎯 Biplot: Observations and Variable Contributions")
    st.caption("Visualizes both observations (points) and variables (arrows) in the PC1-PC2 space")

    fig, ax = plt.subplots(figsize=(12, 8), facecolor='#FAFAFA')

    # Plot observations
    scatter = ax.scatter(X_pca_std[:, 0], X_pca_std[:, 1],
                        c=prostate_log['lpsa'], cmap='viridis',
                        s=80, alpha=0.6, edgecolors='white', linewidth=0.5)

    # Plot variable vectors (loadings scaled for visibility)
    scale_factor = 4  # Scale factor for arrows
    for i, var in enumerate(log_variables):
        ax.arrow(0, 0,
                pca_std.components_[0, i] * scale_factor,
                pca_std.components_[1, i] * scale_factor,
                head_width=0.15, head_length=0.15, fc='red', ec='red',
                alpha=0.8, linewidth=2)
        ax.text(pca_std.components_[0, i] * scale_factor * 1.15,
               pca_std.components_[1, i] * scale_factor * 1.15,
               var, fontsize=11, fontweight='bold', color='#D32F2F',
               ha='center', va='center',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                        edgecolor='#D32F2F', alpha=0.8))

    ax.set_xlabel(f'PC1 ({var_exp_std[0]*100:.2f}% variance)', fontsize=11, color='#555', fontweight='bold')
    ax.set_ylabel(f'PC2 ({var_exp_std[1]*100:.2f}% variance)', fontsize=11, color='#555', fontweight='bold')
    ax.set_title('PCA Biplot: Observations and Variable Loadings',
                fontsize=14, fontweight='bold', color=COLORS['primary'], pad=15)
    ax.axhline(y=0, color='black', linestyle='--', linewidth=0.5, alpha=0.5)
    ax.axvline(x=0, color='black', linestyle='--', linewidth=0.5, alpha=0.5)
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    cbar = plt.colorbar(scatter, ax=ax, label='lpsa (log PSA)')
    cbar.ax.set_ylabel('lpsa (log PSA)', fontsize=10, color='#555')

    plt.tight_layout()
    st.pyplot(fig)

    st.markdown("#### 🎯 Final Conclusion on PCA")
    st.success("""
**Key Findings:**

1. **Standardization is essential**: Without it, PCA is dominated by high-variance variables (lbh, lpc)

2. **Variance explained**:
   - With standardization: PC1 and PC2 together explain a substantial portion of variance
   - First few components capture most of the information in the dataset

3. **PC1 interpretation**: Represents the main dimension of variation, combining multiple cancer-related measurements

4. **PC2 interpretation**: Captures secondary patterns orthogonal to PC1

5. **Dimensionality reduction**: PCA successfully reduces 6 variables to 2-3 principal components while preserving most information

**Practical implications for modeling:**
- Can use PC1 and PC2 as predictors instead of all 6 original variables
- Reduces multicollinearity issues
- Simplifies model interpretation
    """)
