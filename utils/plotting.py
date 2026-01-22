"""
Plotting utilities and styling functions.
"""
from config.constants import COLORS


def style_plot(ax, title, xlabel, ylabel):
    """
    Apply consistent styling to matplotlib axes.

    Parameters:
    -----------
    ax : matplotlib.axes.Axes
        The axes object to style
    title : str
        Plot title
    xlabel : str
        X-axis label
    ylabel : str
        Y-axis label
    """
    ax.set_title(title, fontsize=12, fontweight='bold',
                 color=COLORS['primary'], pad=10)
    ax.set_xlabel(xlabel, fontsize=10, color='#555')
    ax.set_ylabel(ylabel, fontsize=10, color='#555')
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#CCCCCC')
    ax.spines['bottom'].set_color('#CCCCCC')


def format_interpretation(interp_dict):
    """
    Format interpretation text from dictionary.

    Parameters:
    -----------
    interp_dict : dict
        Dictionary with 'title', 'points', and 'conclusion' keys

    Returns:
    --------
    str
        Formatted markdown text
    """
    points_text = '\n'.join([f"• {point}" for point in interp_dict['points']])
    return f"**{interp_dict['title']}**\n\n{points_text}\n\n→ {interp_dict['conclusion']}"
