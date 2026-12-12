
# Day 6: Correlation Analysis

## 1. Introduction
Correlation analysis helps us understand the relationship
between unemployment, estimated employment, and labour
force participation.

## 2. Variables Used
- Estimated Unemployment Rate (%)
- Estimated Employed
- Estimated Labour Participation Rate (%)

## 3. Correlation Results

| Variable Relationship | Correlation |
|---|---:|
| Unemployment vs Employment | -0.22 |
| Unemployment vs Labour Participation | 0.00 |
| Employment vs Labour Participation | 0.01 |

## 4. Key Findings

- Unemployment and estimated employment show a weak
  negative correlation of -0.22.
- Unemployment and labour participation show almost
  no linear correlation (0.00).
- Estimated employment and labour participation also
  show almost no linear correlation (0.01).

## 5. Visualization
A correlation heatmap was created using Seaborn
to display the relationships between the variables.

![Correlation Heatmap](../images/correlation_heatmap.png)

## 6. Conclusion
The analysis indicates a weak negative relationship
between unemployment and estimated employment.
The other two variable pairs show almost no linear
relationship in this dataset.

Correlation does not imply causation.

## 7. Tools Used
Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook.
