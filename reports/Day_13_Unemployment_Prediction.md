
import os

os.makedirs("reports", exist_ok=True)

report = """
# Day 13: Unemployment Rate Prediction

## 1. Objective
The objective was to build machine learning models to predict
the estimated unemployment rate using employment and
labour participation data.

## 2. Dataset
- Dataset: Cleaned Indian Unemployment Dataset
- Total observations: 740
- Target variable: Estimated Unemployment Rate (%)

## 3. Input Features
- Estimated Employed
- Estimated Labour Participation Rate (%)
- Region
- Area
- Year
- Month

Categorical variables were converted into numerical
dummy variables using Pandas.

## 4. Data Splitting
The data was sorted chronologically.
The earlier 80% of dates were used for training,
and the remaining dates were used for testing.

## 5. Models Implemented

### Linear Regression
A Linear Regression model was implemented using
NumPy's least-squares method.

### Random Forest-style Ensemble
A custom ensemble of 100 bootstrap-sampled,
one-level decision trees (decision stumps) was
implemented using NumPy.

Note: This is an educational approximation and
not the full Random Forest algorithm.

Scikit-learn could not be used because Windows
Application Control blocked its compiled components.

## 6. Model Evaluation

| Metric | Linear Regression | Random Forest-style |
|---|---:|---:|
| MAE | 13.3213 | 13.1887 |
| MSE | 372.7492 | 368.9544 |
| R2 Score | -0.4337 | -0.4191 |

## 7. Results and Interpretation
The Random Forest-style ensemble performed slightly
better than Linear Regression across all three metrics.

However, both models produced negative R2 scores.
This indicates that their predictions performed worse
than a baseline that predicts the training target mean
on the test dataset.

Therefore, neither model is sufficiently accurate
for reliable real-world unemployment forecasting.

## 8. Limitations
- The dataset covers a relatively short historical period.
- The test set contains later dates than the training set.
- The models use a limited set of input features.
- The custom ensemble is a simplified educational model.

## 9. Conclusion
This project demonstrated data preparation, chronological
train-test splitting, regression model implementation,
prediction, and model evaluation.

The Random Forest-style ensemble achieved slightly
lower prediction errors, but further data collection,
feature engineering, and model improvements are needed
to improve prediction performance.
"""

with open(
    "reports/Day_13_Unemployment_Prediction.md",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

print("Day 13 report created successfully!")
