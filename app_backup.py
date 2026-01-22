import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math
import seaborn as sns
from matplotlib.gridspec import GridSpec
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# ============= CONSTANTS =============
# Color palette
COLORS = {
    'primary': '#1E88E5',
    'secondary': '#26C6DA',
    'accent': '#FF6F00',
    'teal': '#00897B',
    'purple': '#7E57C2',
    'gradient': ['#667eea', '#764ba2']
}

# Plot style configuration
PLOT_STYLE = {
    'figure.facecolor': '#FAFAFA',
    'axes.facecolor': 'white',
    'axes.edgecolor': '#CCCCCC',
    'axes.labelcolor': '#333333',
    'axes.grid': True,
    'grid.alpha': 0.3,
    'grid.color': '#CCCCCC',
    'xtick.color': '#666666',
    'ytick.color': '#666666',
    'font.size': 10
}

# Long text contents
INTERPRETATIONS_1 = {
    'lpsa_lvol': {
        'title': 'lpsa vs lvol',
        'points': ['Nearly linear relationship', 'Low dispersion of points'],
        'conclusion': 'As prostate volume increases, PSA tends to increase.'
    },
    'lpsa_lwht': {
        'title': 'lpsa vs lwht',
        'points': ['Greater dispersion than for *lpsa vs lvol*', 'Overall trend nevertheless identifiable'],
        'conclusion': 'Prostate weight appears to be linked to PSA, but the relationship is less pronounced.'
    },
    'lpsa_lbh': {
        'title': 'lpsa vs lbh',
        'points': ['Presence of vertical clusters (originally discrete values)', 'High dispersion', 'No clear linearity'],
        'conclusion': 'The *lbh* variable is not very explanatory when considered alone.'
    },
    'lpsa_lpc': {
        'title': 'lpsa vs lpc',
        'points': ['Visible upward trend', 'Moderate dispersion', 'Presence of a few extreme values'],
        'conclusion': '*lpc* appears to be a relevant explanatory variable'
    },
    'lpsa_lage': {
        'title': 'PSA vs. age',
        'points': ['Highly dispersed scatter plot', 'No clear linear trend observable'],
        'conclusion': 'Age appears to have a limited influence on PSA'
    }
}

GENERAL_CONCLUSION_1 = """
Logarithmic transformation of the variables reduces the concentration of points and makes the relationships easier to read.
The variables *lvol* and *lpc* show the strongest relationships with *lpsa*, suggesting that they are good candidates for an explanatory model.
Conversely, *lbh* and *lage* appear to be less informative and explanatory when taken in isolation.
"""

THEORETICAL_ANSWER_1 = {
    'Perfectly correlated variables': {
        'title': 'No, it is NOT recommended to include both variables in the PCA analysis.',
        'points': ['Complete redundancy of information', 'Artificial inflation of dimensionality'],
        'description': ['Two perfectly correlated variables (r = ±1) contain exactly the same information. One is simply a linear transformation of the other, so including both adds no value to the analysis.', 'Keeping both variables artificially increases the number of dimensions without enriching the data structure, which runs counter to the main objective of PCA, which is dimension reduction.'],
        'conclusion': 'No, it is NOT recommended to include both variables in the PCA analysis.'
    },

    'Completely uncorrelated variables': {
        'title': 'Yes, it is entirely appropriate to include both variables in the PCA analysis.',
        'points': ['Effective size reduction'],
        'description': ['PCA can assess the relative importance of each independent variable and determine which ones contribute most to the variance. This is exactly the scenario where PCA can perform informed and optimal dimension reduction.'],
        'conclusion': 'Yes, it is entirely appropriate to include both variables in the PCA analysis.'
    }
}


# ============= HELPER FUNCTIONS =============
def style_plot(ax, title, xlabel, ylabel):
    """Apply consistent styling to matplotlib axes"""
    ax.set_title(title, fontsize=12, fontweight='bold',
                 color=COLORS['primary'], pad=10)
    ax.set_xlabel(xlabel, fontsize=10, color='#555')
    ax.set_ylabel(ylabel, fontsize=10, color='#555')
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#CCCCCC')
    ax.spines['bottom'].set_color('#CCCCCC')


def format_interpretation(key):
    """Format interpretation text from dictionary"""
    interp = INTERPRETATIONS_1[key]
    points_text = '\n'.join([f"• {point}" for point in interp['points']])
    return f"**{interp['title']}**\n\n{points_text}\n\n→ {interp['conclusion']}"


# Page configuration
st.set_page_config(
    page_title="Data science project : prostate dataset",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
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

# Load data


@st.cache_data
def load_data():
    return pd.read_csv("C:\\Users\\peraz\\Documents\\ISEP\\A1\\S1\\IF.1105-Data\\DataScience\\Prostate\\prostate.txt", sep=r"\s+")


prostate = load_data()

# Sidebar
with st.sidebar:
    st.markdown('## Navigation')

    section = st.radio(
        "Go to section:",
        ["🏠 Overview", "📈 Data exploration - descriptive statistics", "🔗 Correlations - PCA",
            "📉 Linear regression", "🎯 Confidence Intervals", "📋 Conlusion"]
    )
    st.markdown("---")
    st.markdown("### 📁 Dataset Info")
    st.info(
        f"**Observations:** {prostate.shape[0]}\n\n**Variables:** {prostate.shape[1]}")
    st.markdown("---")
    st.markdown("### 🔬 Variables")
    st.markdown("""
    - **vol**: Volume of cancer
    - **wht**: Prostate weight
    - **age**: Patient age
    - **bh**: Quantity of benign hyperplasia. Benign hyperplasia is a benign tumor of the prostate.
    - **pc**: Capsular penetration
    - **psa**: Level of prostate-specific antigen
    """)

# Main content
st.markdown('<h1 class="main-header">Prostate dataset analysis</h1>',
            unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666;">Paul-Emile, Ghasper, Adrien</p>',
            unsafe_allow_html=True)


# Overview Section
if section == "🏠 Overview":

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


elif section == "📈 Data exploration - descriptive statistics":
    st.markdown('<h2 class="section-header">Descriptive statistics</h2>',
                unsafe_allow_html=True)

    st.markdown("### Statistical Summary")
    st.dataframe(prostate.describe().style.background_gradient(
        cmap='RdYlGn'), use_container_width=True)
    st.markdown("---")
# vizualisations
    variables = ["vol", "wht", "age", "bh", "pc", "psa"]
    st.markdown('<h2 class="section-header">Histograms</h2>',
                unsafe_allow_html=True)
    st.caption(
        "Distribution visualization • Normality • Symmetry • Value concentration")

    fig, axes = plt.subplots(2, 3, figsize=(15, 8), facecolor='#FAFAFA')
    colors_hist = ['#1E88E5', '#26C6DA',
        '#00897B', '#7E57C2', '#FF6F00', '#E91E63']

    for ax, var, color in zip(axes.flatten(), variables, colors_hist):
        ax.hist(prostate[var], bins=15, color=color,
                alpha=0.7, edgecolor='white', linewidth=1.2)
        style_plot(ax, f"Distribution of {var}", var, "Frequency")

    plt.tight_layout(pad=2.0)
    st.pyplot(fig)

    st.markdown("---")

    # boxplots
    st.markdown('<h2 class="section-header">Boxplots</h2>',
                unsafe_allow_html=True)
    st.caption("Viewing important statistics • Median • Quartiles • Min/Max")

    fig, axes = plt.subplots(2, 3, figsize=(15, 8), facecolor='#FAFAFA')
    colors_box = ['#1E88E5', '#26C6DA', '#00897B',
        '#7E57C2', '#FF6F00', '#E91E63']

    for ax, var, color in zip(axes.flatten(), variables, colors_box):
        bp = ax.boxplot(prostate[var], showmeans=True,
                       patch_artist=True,
                       meanprops={"marker": "D", "markerfacecolor": "#FF6F00",
                                 "markeredgecolor": "#FF6F00", "markersize": 6},
                       boxprops={"facecolor": color,
                           "alpha": 0.6, "linewidth": 1.5},
                       medianprops={"color": "#D32F2F", "linewidth": 2},
                       whiskerprops={"linewidth": 1.5, "color": "#666"},
                       capprops={"linewidth": 1.5, "color": "#666"})
        style_plot(ax, f"Boxplot of {var}", var, "Value")

    plt.tight_layout(pad=2.0)
    st.pyplot(fig)

    st.markdown('<h2 class="section-header">Scatter Plots - Log Transformation</h2>',
                unsafe_allow_html=True)
    st.caption("Better graph reading • Improved interpretation of results")

    # Log transformation of variables
    prostate["lvol"] = np.log(prostate["vol"])
    prostate["lwht"] = np.log(prostate["wht"])
    prostate["lbh"] = np.log(prostate["bh"])
    prostate["lpc"] = np.log(prostate["pc"])
    prostate["lpsa"] = np.log(prostate["psa"])
    prostate["lage"] = np.log(prostate["age"])

    pairs = [("lvol", "lpsa"), ("lwht", "lpsa"),
              ("lbh", "lpsa"), ("lpc", "lpsa"), ("lage", "lpsa")]
    log_vars = ['lvol', 'lwht', 'lbh', 'lpc', 'lage', 'lpsa']
    scatter_colors = ['#1E88E5', '#26C6DA', '#00897B', '#7E57C2', '#FF6F00']

    # Create figure with GridSpec
    fig = plt.figure(figsize=(15, 17), facecolor='#FAFAFA')
    gs = GridSpec(5, 2, width_ratios=[2, 1], hspace=0.4, wspace=0.3)

    # LEFT: Scatter plots
    for i, ((x, y), color) in enumerate(zip(pairs, scatter_colors)):
        ax = fig.add_subplot(gs[i, 0])
        ax.scatter(prostate[x], prostate[y], color=color, alpha=0.65, s=60,
                  edgecolors='white', linewidth=0.5)
        style_plot(ax, f"{y} vs {x}", x, y)

    # RIGHT: Heatmap
    ax_heatmap = fig.add_subplot(gs[:, 1])
    corr_lpsa = prostate[log_vars].corr()[['lpsa']].sort_values(
        by='lpsa', ascending=False)
    sns.heatmap(corr_lpsa, annot=True, fmt=".2f", cmap="RdBu_r", linewidths=2,
               cbar_kws={"label": "Correlation", "shrink": 0.8},
               ax=ax_heatmap, vmin=-1, vmax=1, annot_kws={"size": 11, "weight": "bold"})
    ax_heatmap.set_title("Correlation with LPSA", fontsize=14, fontweight='bold',
                        color=COLORS['primary'], pad=15)

    st.pyplot(fig)

    with st.expander("📊 View Detailed Interpretation"):
        cols = st.columns(2)

        # Display interpretations in a cleaner format
        for idx, key in enumerate(INTERPRETATIONS_1.keys()):
            with cols[idx % 2]:
                st.markdown(f"##### {INTERPRETATIONS_1[key]['title']}")
                for point in INTERPRETATIONS_1[key]['points']:
                    st.markdown(f"• {point}")
                st.info(f"→ {INTERPRETATIONS_1[key]['conclusion']}")
                st.markdown("---")

        # General conclusion
        st.markdown("### 🎯 General Conclusion")
        st.success(GENERAL_CONCLUSION_1.strip())


elif section == "🔗 Correlations - PCA":
    st.markdown('<h2 class="section-header">PCA and correlations</h2>',
                unsafe_allow_html=True)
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
    st.markdown('<h3 class="header">Variance Analysis & Standardization Decision</h3>',
                unsafe_allow_html=True)
    st.caption("Calculate variance of each variable and determine if standardization is necessary before PCA")

    # Log transformation of variables (same as in data exploration)
    prostate["lvol"] = np.log(prostate["vol"])
    prostate["lwht"] = np.log(prostate["wht"])
    prostate["lbh"] = np.log(prostate["bh"])
    prostate["lpc"] = np.log(prostate["pc"])
    prostate["lpsa"] = np.log(prostate["psa"])
    prostate["lage"] = np.log(prostate["age"])

    # Calculate variance for each log-transformed variable
    log_variables = ["lvol", "lwht", "lage", "lbh", "lpc", "lpsa"]
    variances = prostate[log_variables].var()

    # === STEP 1: Calculate and Display Variances ===
    st.markdown("#### 📊 Step 1: Calculate Variance of Each Log-Transformed Variable")

    variance_df = pd.DataFrame({
        'Variable': log_variables,
        'Variance': variances.values,
        'Std Deviation': np.sqrt(variances.values),
        'Mean': prostate[log_variables].mean().values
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

    st.markdown("---")
    st.markdown('<h3 class="header">Principal Component Analysis (PCA)</h3>',
                unsafe_allow_html=True)
    st.caption("Dimensionality reduction and feature extraction")

    # Prepare data for PCA
    X = prostate[log_variables].values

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
                        c=prostate['lpsa'], cmap='viridis',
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


