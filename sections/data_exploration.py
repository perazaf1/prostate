"""
Data exploration section with descriptive statistics and visualizations.
"""
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.gridspec import GridSpec

from config.constants import (COLORS, VARIABLES, COLORS_HIST, COLORS_BOX,
                               SCATTER_COLORS, LOG_VARIABLES, INTERPRETATIONS_1,
                               GENERAL_CONCLUSION_1)
from utils.plotting import style_plot
from utils.data_loader import add_log_transformations


def render_data_exploration(prostate):
    """
    Render the data exploration section with histograms, boxplots, and scatter plots.

    Parameters:
    -----------
    prostate : pandas.DataFrame
        The prostate dataset
    """
    st.markdown('<h2 class="section-header">Descriptive statistics</h2>',
                unsafe_allow_html=True)

    st.markdown("### Statistical Summary")
    st.dataframe(prostate.describe().style.background_gradient(
        cmap='RdYlGn'), use_container_width=True)
    st.markdown("---")

    # ============= HISTOGRAMS =============
    st.markdown('<h2 class="section-header">Histograms</h2>',
                unsafe_allow_html=True)
    st.caption(
        "Distribution visualization • Normality • Symmetry • Value concentration")

    fig, axes = plt.subplots(2, 3, figsize=(15, 8), facecolor='#FAFAFA')

    for ax, var, color in zip(axes.flatten(), VARIABLES, COLORS_HIST):
        ax.hist(prostate[var], bins=15, color=color,
                alpha=0.7, edgecolor='white', linewidth=1.2)
        style_plot(ax, f"Distribution of {var}", var, "Frequency")

    plt.tight_layout(pad=2.0)
    st.pyplot(fig)

    st.markdown("---")

    # ============= BOXPLOTS =============
    st.markdown('<h2 class="section-header">Boxplots</h2>',
                unsafe_allow_html=True)
    st.caption("Viewing important statistics • Median • Quartiles • Min/Max")

    fig, axes = plt.subplots(2, 3, figsize=(15, 8), facecolor='#FAFAFA')

    for ax, var, color in zip(axes.flatten(), VARIABLES, COLORS_BOX):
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

    # ============= SCATTER PLOTS WITH LOG TRANSFORMATION =============
    st.markdown('<h2 class="section-header">Scatter Plots - Log Transformation</h2>',
                unsafe_allow_html=True)
    st.caption("Better graph reading • Improved interpretation of results")

    # Add log transformations
    prostate_log = add_log_transformations(prostate)

    pairs = [("lvol", "lpsa"), ("lwht", "lpsa"),
              ("lbh", "lpsa"), ("lpc", "lpsa"), ("lage", "lpsa")]

    # Create figure with GridSpec
    fig = plt.figure(figsize=(15, 17), facecolor='#FAFAFA')
    gs = GridSpec(5, 2, width_ratios=[2, 1], hspace=0.4, wspace=0.3)

    # LEFT: Scatter plots
    for i, ((x, y), color) in enumerate(zip(pairs, SCATTER_COLORS)):
        ax = fig.add_subplot(gs[i, 0])
        ax.scatter(prostate_log[x], prostate_log[y], color=color, alpha=0.65, s=60,
                  edgecolors='white', linewidth=0.5)
        style_plot(ax, f"{y} vs {x}", x, y)

    # RIGHT: Heatmap
    ax_heatmap = fig.add_subplot(gs[:, 1])
    corr_lpsa = prostate_log[LOG_VARIABLES].corr()[['lpsa']].sort_values(
        by='lpsa', ascending=False)
    sns.heatmap(corr_lpsa, annot=True, fmt=".2f", cmap="RdBu_r", linewidths=2,
               cbar_kws={"label": "Correlation", "shrink": 0.8},
               ax=ax_heatmap, vmin=-1, vmax=1, annot_kws={"size": 11, "weight": "bold"})
    ax_heatmap.set_title("Correlation with LPSA", fontsize=14, fontweight='bold',
                        color=COLORS['primary'], pad=15)

    st.pyplot(fig)

    # ============= INTERPRETATIONS =============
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
