# 🔬 Prostate Cancer Data Analysis

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)

An interactive **Streamlit dashboard** for analyzing prostate cancer data, focusing on understanding the factors that influence **PSA (Prostate-Specific Antigen)** levels.

## 📋 Overview

This project analyzes data from **81 patients** who underwent radical prostatectomy. The goal is to explore relationships between PSA levels and various prostate-related measurements using statistical methods and machine learning techniques.


### Link for the project
https://prostate-datascience.streamlit.app/

### 🎯 Study Objectives

- Explore and visualize the distribution of clinical variables
- Identify correlations between prostate measurements and PSA levels
- Build predictive models using linear and multiple regression
- Perform dimensionality reduction with PCA

## 🗂️ Dataset Variables

| Variable | Description |
|----------|-------------|
| `vol` | Cancer volume (cm³) |
| `wht` | Prostate weight (g) |
| `age` | Patient age (years) |
| `bh` | Benign prostatic hyperplasia amount |
| `pc` | Capsular penetration |
| `psa` | Prostate-Specific Antigen level (mg/ml) |

> **Note**: Logarithmic transformations (`lvol`, `lwht`, `lbh`, `lpc`, `lpsa`) are applied for better statistical analysis.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/prostate-analysis.git
   cd prostate-analysis
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## 📊 Features

### 1. Overview
- Medical context and study background
- Dataset description and variable explanations

### 2. Data Exploration
- **Descriptive statistics** (mean, median, std, quartiles)
- **Histograms** for distribution analysis
- **Boxplots** for outlier detection
- **Scatter plots** with log transformations

### 3. PCA Analysis
- Principal Component Analysis for dimensionality reduction
- Variance explained by each component
- Variable contributions visualization

### 4. Linear Regression
- Simple linear regression (lpsa ~ lvol)
- Model diagnostics and residual analysis
- Confidence intervals for predictions

### 5. Multiple Linear Regression
- **Multicollinearity analysis** with correlation heatmap
- **Best Subset Selection** for feature selection
- Model comparison using adjusted R²
- Hypothesis testing for coefficients

### 6. Conclusion
- Summary of key findings
- Statistical insights and recommendations

## 🏗️ Project Structure

```
Prostate/
├── app.py                 # Main Streamlit application
├── prostate.txt           # Dataset
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── CLAUDE.md              # AI assistant guidelines
│
├── config/
│   ├── __init__.py
│   └── constants.py       # Colors, variables, interpretations
│
├── sections/
│   ├── __init__.py
│   ├── overview.py        # Overview section
│   ├── data_exploration.py # Data exploration & visualizations
│   ├── pca_analysis.py    # PCA analysis
│   ├── linear_regression.py # Simple linear regression
│   ├── multiple_linear_regression.py # Multiple regression
│   └── conclusion.py      # Conclusion section
│
└── utils/
    ├── __init__.py
    ├── data_loader.py     # Data loading utilities
    └── plotting.py        # Plotting helper functions
```

## 🛠️ Technologies Used

- **[Streamlit](https://streamlit.io/)** - Web application framework
- **[Pandas](https://pandas.pydata.org/)** - Data manipulation
- **[NumPy](https://numpy.org/)** - Numerical computations
- **[Matplotlib](https://matplotlib.org/)** - Data visualization
- **[Seaborn](https://seaborn.pydata.org/)** - Statistical graphics
- **[scikit-learn](https://scikit-learn.org/)** - Machine learning
- **[SciPy](https://scipy.org/)** - Scientific computing

## 📈 Sample Visualizations

The dashboard includes:
- 📊 Interactive histograms and boxplots
- 🔥 Correlation heatmaps
- 📉 Regression plots with confidence bands
- 🎯 PCA biplots and scree plots

## 👥 Authors

- **ISEP Data Science Project** - IF.1105-Data Course

## 📄 License

This project is for educational purposes as part of the ISEP Data Science curriculum.

---

<p align="center">
  Made with ❤️ using Streamlit
</p>
