"""
Configuration constants for the Prostate dataset analysis application.
Contains colors, plot styles, and long text content.
"""

# ============= COLOR PALETTE =============
COLORS = {
    'primary': '#1E88E5',
    'secondary': '#26C6DA',
    'accent': '#FF6F00',
    'teal': '#00897B',
    'purple': '#7E57C2',
    'gradient': ['#667eea', '#764ba2']
}

# ============= PLOT STYLE CONFIGURATION =============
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

# ============= SCATTER PLOT INTERPRETATIONS =============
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

# ============= THEORETICAL ANSWERS =============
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

# ============= COLOR LISTS FOR VISUALIZATIONS =============
COLORS_HIST = ['#1E88E5', '#26C6DA', '#00897B', '#7E57C2', '#FF6F00', '#E91E63']
COLORS_BOX = ['#1E88E5', '#26C6DA', '#00897B', '#7E57C2', '#FF6F00', '#E91E63']
SCATTER_COLORS = ['#1E88E5', '#26C6DA', '#00897B', '#7E57C2', '#FF6F00']

# ============= VARIABLE DEFINITIONS =============
VARIABLES = ["vol", "wht", "age", "bh", "pc", "psa"]
LOG_VARIABLES = ['lvol', 'lwht', 'lbh', 'lpc', 'lage', 'lpsa']

# ============= VARIABLE DESCRIPTIONS =============
VARIABLE_DESCRIPTIONS = """
- **vol**: Volume of cancer
- **wht**: Prostate weight
- **age**: Patient age
- **bh**: Quantity of benign hyperplasia. Benign hyperplasia is a benign tumor of the prostate.
- **pc**: Capsular penetration
- **psa**: Level of prostate-specific antigen
"""
