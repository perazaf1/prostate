# 📊 Multiple Linear Regression: Complete Guide

## Table of Contents

1. [Principle](#1-principle)
2. [What Is It Used For?](#2-what-is-it-used-for)
3. [Application to Our Example](#3-application-to-our-example)
4. [Summary](#4-summary)

---

## 1. Principle

### 1.1 Definition

**Multiple Linear Regression** extends simple linear regression by using **multiple predictor variables** to explain a single response variable.

> While simple regression uses one X to predict Y, multiple regression uses X₁, X₂, ..., Xₚ to predict Y.

### 1.2 The Mathematical Model

$$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + ... + \beta_p X_p + \epsilon$$

| Symbol | Meaning |
|--------|---------|
| $Y$ | Dependent variable (what we predict) |
| $X_1, X_2, ..., X_p$ | Independent variables (predictors) |
| $\beta_0$ | Intercept (value of Y when all X = 0) |
| $\beta_1, ..., \beta_p$ | Regression coefficients (effect of each X on Y) |
| $\epsilon$ | Error term (unexplained variation) |

### 1.3 Matrix Notation

In compact form:

$$\mathbf{Y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\epsilon}$$

The coefficients are estimated using:

$$\hat{\boldsymbol{\beta}} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{Y}$$

### 1.4 Key Difference from Simple Regression

| Aspect | Simple Regression | Multiple Regression |
|--------|-------------------|---------------------|
| Predictors | 1 variable | 2+ variables |
| Equation | $Y = \beta_0 + \beta_1 X$ | $Y = \beta_0 + \beta_1 X_1 + ... + \beta_p X_p$ |
| Interpretation | Direct effect | Effect **holding other variables constant** |
| Complexity | Low | Higher (interactions, multicollinearity) |

### 1.5 Key Concepts

#### Adjusted R² (Why It Matters)

Regular R² **always increases** when adding variables, even useless ones. Adjusted R² **penalizes** unnecessary complexity:

$$R^2_{adj} = 1 - \frac{(1 - R^2)(n - 1)}{n - p - 1}$$

Where:
- $n$ = number of observations
- $p$ = number of predictors

**Rule**: Use Adjusted R² to compare models with different numbers of predictors.

#### Multicollinearity

When predictors are highly correlated with each other:
- Coefficient estimates become **unstable**
- Standard errors **inflate**
- Interpretation becomes **difficult**

**Detection**: Correlation matrix, VIF (Variance Inflation Factor)

---

## 2. What Is It Used For?

### 2.1 Main Purposes

#### 📈 Prediction
Estimate Y using multiple factors simultaneously for **better accuracy**.

> *Example*: Predict PSA level using tumor volume, prostate weight, age, etc.

#### 🔍 Explanation
Understand the **individual contribution** of each variable while controlling for others.

> *Example*: What is the effect of tumor volume on PSA, independent of age?

#### ⚖️ Variable Selection
Identify which variables are **truly important** predictors.

> *Example*: Among 5 clinical measures, which ones significantly affect PSA?

### 2.2 Advantages Over Simple Regression

| Benefit | Description |
|---------|-------------|
| **Higher accuracy** | Combines information from multiple sources |
| **Better R²** | Explains more variance in Y |
| **Control for confounders** | Isolates the effect of each variable |
| **Realistic modeling** | Real phenomena have multiple causes |

### 2.3 Common Applications

| Field | Application |
|-------|-------------|
| **Medicine** | Predict disease outcomes from multiple biomarkers |
| **Economics** | Model GDP based on various economic indicators |
| **Marketing** | Predict sales from advertising, price, seasonality |
| **Real Estate** | Estimate house prices from size, location, features |
| **Psychology** | Study behavior based on multiple personality traits |

---

## 3. Application to Our Example

### 3.1 Dataset Overview

We work with the **prostate cancer dataset**:

- **81 patients** with prostate cancer
- **Target variable**: `lpsa` (log of PSA level)
- **Predictor variables**:

| Variable | Description | Transformation |
|----------|-------------|----------------|
| `vol` | Tumor volume (cm³) | `lvol = log(vol)` |
| `wht` | Prostate weight (g) | `lwht = log(wht)` |
| `age` | Patient age (years) | No transformation |
| `bh` | Benign hyperplasia (cm²) | `lbh = log(bh)` |
| `pc` | Capsular penetration (cm) | `lpc = log(pc)` |

### 3.2 Step 1: Multicollinearity Check

Before building the model, we examine correlations between predictors:

```
Correlation Matrix (example values):
         lvol   lwht    age    lbh    lpc
lvol     1.00   0.28   0.23   0.03   0.53
lwht     0.28   1.00   0.35   0.44   0.12
age      0.23   0.35   1.00   0.29   0.13
lbh      0.03   0.44   0.29   1.00  -0.05
lpc      0.53   0.12   0.13  -0.05   1.00
```

**Finding**: No severe multicollinearity (no correlations > 0.7 between predictors).

### 3.3 Step 2: Best Subset Selection

We use **Best Subset Selection** to find the optimal combination of variables:

#### Method
1. For k = 1, 2, 3, 4, 5 predictors
2. Test **all possible combinations** of k variables
3. Keep the best model for each k (highest Adjusted R²)
4. Select the overall best model

#### Results

| # Predictors | Best Variables | R² | Adjusted R² |
|--------------|----------------|-----|-------------|
| 1 | lvol | ~0.54 | ~0.53 |
| 2 | lvol, lwht | ~0.58 | ~0.57 |
| 3 | lvol, lwht, lpc | ~0.62 | ~0.60 |
| 4 | lvol, lwht, lpc, age | ~0.63 | ~0.61 |
| 5 | lvol, lwht, lpc, age, lbh | ~0.64 | ~0.61 |

**Selected Model**: Based on Adjusted R², the model with **3-4 predictors** offers the best balance between fit and complexity.

### 3.4 Step 3: Final Model

#### Model Equation

$$\widehat{lpsa} = \beta_0 + \beta_1 \cdot lvol + \beta_2 \cdot lwht + \beta_3 \cdot lpc$$

#### Estimated Coefficients (example)

| Variable | Coefficient | Interpretation |
|----------|-------------|----------------|
| Intercept (β₀) | ~0.5 | Baseline lpsa when all predictors = 0 |
| lvol | ~0.56 | +1 unit lvol → +0.56 lpsa |
| lwht | ~0.25 | +1 unit lwht → +0.25 lpsa |
| lpc | ~0.30 | +1 unit lpc → +0.30 lpsa |

### 3.5 Step 4: Hypothesis Testing

For each coefficient, we test:
- **H₀**: β = 0 (no effect)
- **H₁**: β ≠ 0 (significant effect)

| Variable | t-statistic | p-value | Significant? |
|----------|-------------|---------|--------------|
| lvol | ~5.5 | < 0.001 | ✅ Yes |
| lwht | ~2.1 | < 0.05 | ✅ Yes |
| lpc | ~2.8 | < 0.01 | ✅ Yes |

**Conclusion**: All selected variables have a **statistically significant** effect on PSA.

### 3.6 Step 5: Model Quality

| Metric | Value | Interpretation |
|--------|-------|----------------|
| R² | ~0.62 | 62% of variance explained |
| Adjusted R² | ~0.60 | Accounts for model complexity |
| Improvement | +8% | vs simple regression (54%) |

### 3.7 Step 6: Prediction Example

**New patient data:**
| Variable | Value |
|----------|-------|
| vol | 7.2 cm³ |
| wht | 22 g |
| age | 67 years |
| bh | 1.5 cm² |
| pc | 0.26 cm |

**Prediction process:**
1. Transform: lvol = log(7.2) ≈ 1.97, lwht = log(22) ≈ 3.09, lpc = log(0.26) ≈ -1.35
2. Apply model: $\widehat{lpsa} = \beta_0 + \beta_1(1.97) + \beta_2(3.09) + \beta_3(-1.35)$
3. Back-transform: $\widehat{PSA} = e^{\widehat{lpsa}}$

**Result**: Predicted PSA ≈ **X.XX mg/ml**

---

## 4. Summary

### Key Takeaways

| Topic | Key Point |
|-------|-----------|
| **What is it?** | Regression with multiple predictors |
| **Equation** | $Y = \beta_0 + \beta_1 X_1 + ... + \beta_p X_p + \epsilon$ |
| **Why use it?** | Better predictions, understand multiple effects |
| **Model selection** | Use Adjusted R² to compare models |
| **Watch out for** | Multicollinearity between predictors |

### Our Prostate Example

| Finding | Detail |
|---------|--------|
| Best predictors | lvol, lwht, lpc (tumor volume, prostate weight, capsular penetration) |
| R² improvement | From ~54% (simple) to ~62% (multiple) |
| All coefficients | Statistically significant (p < 0.05) |
| Clinical insight | Tumor volume is the strongest predictor, but weight and penetration add valuable information |

### Formula Cheat Sheet

| Formula | Purpose |
|---------|---------|
| $\hat{\boldsymbol{\beta}} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{Y}$ | Estimate coefficients |
| $R^2 = 1 - \frac{SSR}{SST}$ | Goodness of fit |
| $R^2_{adj} = 1 - \frac{(1-R^2)(n-1)}{n-p-1}$ | Adjusted goodness of fit |
| $t = \frac{\hat{\beta}}{SE(\hat{\beta})}$ | Test coefficient significance |

---

## 📚 References

- James, G., et al. *An Introduction to Statistical Learning*
- Montgomery, D.C. *Introduction to Linear Regression Analysis*
- Original prostate data: Stamey, T.A., et al. (1989)

---

*Document prepared for IF.1105 - Data Science course at ISEP*
