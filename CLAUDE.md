# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a data science project analyzing prostate cancer data using Python. The project is a Streamlit web application that provides interactive visualizations and statistical analysis of prostate cancer indicators, specifically focused on understanding factors that influence PSA (Prostate-Specific Antigen) levels.

**Study Context**: Analysis of data from patients who underwent radical prostatectomy, examining the relationship between PSA levels and various prostate-related measurements.

## Architecture

### Single-File Application
The entire application is contained in `app.py` - a Streamlit dashboard with multiple sections:
- Overview (medical context and study goals)
- Data exploration with descriptive statistics
- Correlation analysis and PCA
- Linear regression
- Confidence intervals
- Conclusion

### Data Structure
- `prostate.txt`: Space-separated dataset with 6 variables and 81 observations
- Variables: `vol` (cancer volume), `wht` (prostate weight), `age`, `bh` (benign hyperplasia), `pc` (capsular penetration), `psa` (PSA level)
- The application creates logarithmic transformations of variables: `lvol`, `lwht`, `lbh`, `lpc`, `lage`, `lpsa`

## Running the Application

### Start the Streamlit app
```bash
python -m streamlit run app.py
```

### Activate virtual environment (if needed)
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

## Dependencies

The project uses:
- **streamlit**: Web application framework
- **pandas**: Data manipulation
- **numpy**: Numerical computations
- **matplotlib**: Plotting and visualizations
- **seaborn**: Statistical data visualization

## Data Loading

The data file path is hardcoded in `app.py` at line 71:
```python
pd.read_csv("C:\\Users\\peraz\\Documents\\ISEP\\A1\\S1\\IF.1105-Data\\DataScience\\Prostate\\prostate.txt", sep=r"\s+")
```

**Important**: When modifying the application or moving files, update this absolute path to match the new location. Consider using relative paths for portability:
```python
pd.read_csv("prostate.txt", sep=r"\s+")
```

## Code Organization

### Streamlit Structure
- **Page config**: Lines 9-14 (title, icon, layout)
- **Custom CSS**: Lines 17-64 (styling for headers, metrics, info boxes)
- **Data loading**: Lines 69-74 (with `@st.cache_data` decorator)
- **Sidebar**: Lines 77-98 (navigation and dataset info)
- **Main content**: Lines 101-315 (section-based content using radio button selection)

### Key Components
- Data is cached using `@st.cache_data` decorator for performance
- Navigation uses a radio button in the sidebar to switch between sections
- All visualizations use matplotlib with custom styling
- The app uses conditional rendering based on the selected section

## Development Notes

- The dataset has only 81 rows, making it suitable for in-memory processing
- All data transformations happen at runtime (no preprocessing pipeline)
- The application is read-only - no data modification or user input beyond navigation
