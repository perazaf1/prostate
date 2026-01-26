# 🎤 Oral Presentation: Linear Regression

---

## 1. Introduction

> "Now I'm going to present the **Linear Regression** analysis of our prostate cancer dataset."

- We have **80 patients** with prostate cancer
- Goal: **predict PSA level** (Prostate-Specific Antigen) — an important cancer marker
- We use **log-transformed variables** to linearize relationships

---

## 2. What is Linear Regression?

> "First, let me quickly explain what linear regression is."

- A statistical method to model the **relationship between two variables**
- We fit a **straight line** through the data points
- The equation is: **Y = β₀ + β₁X + ε**
  - β₀ = intercept (value of Y when X = 0)
  - β₁ = slope (how much Y changes when X increases by 1)
  - ε = error term

---

## 3. Finding the Best Predictor

> "Before building our model, we needed to find which variable best predicts PSA."

- We calculated **Pearson correlations** between lpsa and all predictors
- Results:
  - **lvol (tumor volume): r ≈ 0.73** ← strongest correlation
  - lpc (capsular penetration): r ≈ 0.55
  - lwht (prostate weight): r ≈ 0.35
  - lage and lbh: weak correlations

- **Conclusion**: Tumor volume is the **best single predictor** of PSA level

---

## 4. Building the Model

> "So we built a simple linear regression with lvol as the predictor."

- **Model**: lpsa = β₀ + β₁ × lvol

- **Estimated coefficients**:
  - β₀ ≈ 1.5 (intercept)
  - β₁ ≈ 0.7 (slope)

- **Interpretation of β₁**:
  - For each 1-unit increase in lvol, lpsa increases by ~0.7
  - In original scale: when tumor volume is multiplied by ~2.7, PSA increases proportionally

---

## 5. Model Quality

> "Now let's evaluate how good our model is."

### R² (Coefficient of Determination)
- **R² ≈ 0.54** (54% of variance explained)
- This means:
  - ✅ Tumor volume explains **more than half** of PSA variability
  - ⚠️ But **46% remains unexplained** by other factors

### Statistical Significance
- **p-value < 0.001** → highly significant
- The relationship is **NOT due to chance**
- 95% confidence interval for β₁ **does not contain zero**

---

## 6. Model Diagnostics

> "We also validated our model with diagnostic plots."

- **Residuals vs Fitted**: random scatter around zero ✅
- **Q-Q Plot**: points follow the diagonal → residuals are **normally distributed** ✅
- **Histogram**: bell-shaped curve ✅

→ The model **assumptions are satisfied**

---

## 7. Key Findings

> "To summarize our linear regression analysis:"

| Finding | Value |
|---------|-------|
| Best predictor | lvol (tumor volume) |
| Correlation | r = 0.73 |
| R² | ~54% |
| Significance | p < 0.001 |

---

## 8. Limitations & Next Steps

> "However, this simple model has limitations."

### Limitations
- Only **one predictor** → doesn't capture combined effects
- R² of 54% means **room for improvement**

### Solution
- Use **Multiple Linear Regression** with several variables
- Include: lvol, lwht, lpc, lage, lbh together
- This should **improve prediction accuracy**

---

## 9. Conclusion

> "In conclusion..."

- ✅ We found a **strong, significant relationship** between tumor volume and PSA
- ✅ The model is **statistically valid**
- ⚠️ But a **multiple regression model** would be more accurate for clinical use

> "Thank you. Any questions?"

---

## 💡 Quick Reference (Key Numbers to Remember)

| Metric | Value | Meaning |
|--------|-------|---------|
| n | 81 | Number of patients |
| r | 0.73 | Strong positive correlation |
| R² | ~54% | Variance explained |
| p-value | < 0.001 | Highly significant |
| β₁ | ~0.7 | Slope coefficient |
