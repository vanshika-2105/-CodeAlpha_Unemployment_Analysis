# DAY 4 – EXPLORATORY DATA ANALYSIS (EDA)

## 1. Introduction

Exploratory Data Analysis (EDA) is an important step in data analysis that helps us understand patterns, trends, distributions, and relationships within a dataset. In this project, EDA was performed on the Indian unemployment dataset using Python libraries such as Pandas, Matplotlib, and Seaborn.

The main objective was to analyze unemployment rates across different Indian states and regions, understand changes over time, and investigate the possible impact of the COVID-19 pandemic on unemployment.

## 2. Unemployment Rate Distribution Analysis

A histogram was created to understand the distribution of unemployment rates in India.

**Methodology:**
- Used the `histplot()` function from Seaborn.
- Divided unemployment rate observations into 20 intervals (bins).
- Used KDE (Kernel Density Estimation) to display the distribution curve.

**Observations:**
- Most unemployment observations were concentrated between 0% and 10%.
- The highest frequency appeared approximately within the 5%–8% range.
- The frequency decreased as unemployment rates increased.
- A small number of observations showed very high unemployment rates.

The dataset contained 740 valid observations, with a mean unemployment rate of 11.78% and a median of 8.35%. The maximum recorded value was 76.74%.

**Conclusion:**

The distribution was positively skewed (right-skewed), indicating that most observations had relatively lower unemployment rates, while a smaller number had considerably higher rates.

## 3. State-wise Unemployment Analysis

State-wise analysis was performed to compare average unemployment rates across different Indian states and regions.

**Methodology:**
- Grouped the dataset using the `Region` column.
- Calculated the average unemployment rate for each region using `groupby()` and `mean()`.
- Sorted the results in descending order.
- Created a horizontal bar chart using Seaborn.

**Observations:**

The visualization showed considerable differences in unemployment rates across regions.

Regions with higher average unemployment rates included:
1. Tripura
2. Haryana
3. Jharkhand
4. Bihar
5. Himachal Pradesh

Regions with lower average unemployment rates included:
1. Meghalaya
2. Odisha
3. Assam
4. Uttarakhand
5. Gujarat

The values were interpreted approximately from the visualization.

**Conclusion:**

The analysis highlighted regional variations in unemployment across India. Some regions had considerably higher average unemployment rates than others, indicating differences in employment conditions across geographical areas.

## 4. Monthly Unemployment Trend Analysis

Monthly trend analysis was conducted to understand how unemployment rates changed over time.

**Methodology:**
- Converted the Date column into datetime format.
- Extracted monthly periods from the date column.
- Grouped observations by month and calculated the average unemployment rate.
- Created a line chart using Matplotlib.

**Observations:**
- From May 2019 to February 2020, unemployment remained relatively stable.
- In March 2020, the unemployment rate started increasing.
- A sharp increase was observed in April and May 2020.
- The average unemployment rate reached approximately 24.9% in May 2020.
- In June 2020, it declined to approximately 11.9%.

**Conclusion:**

The monthly trend revealed a significant increase in unemployment during the initial months of 2020, followed by a considerable decline in June 2020. This pattern coincided with the COVID-19 pandemic and associated economic disruptions.

## 5. COVID-19 Impact Analysis

A comparative analysis was performed to examine changes in unemployment before and during the initial COVID-19 period.

**Time periods considered:**
- Before COVID-19: May 2019 to February 2020.
- Initial COVID-19 period: March 2020 to June 2020.

**Methodology:**
- Filtered the dataset into two time periods.
- Calculated the average unemployment rate for each period.
- Compared the results using a bar chart.

**Results:**

| Period | Average Unemployment Rate |
|---|---:|
| Before COVID-19 | 9.51% |
| During COVID-19 | 17.77% |
| Difference | 8.26 percentage points |

**Observations:**

The average unemployment rate increased from 9.51% before COVID-19 to 17.77% during the initial COVID-19 period. This represented an increase of 8.26 percentage points, or approximately 86.9% relative to the earlier average.

The findings indicate a substantial deterioration in employment conditions during the initial pandemic
![Unemployment Distribution](../images/unemployment_distribution.png)

![State-wise Unemployment](../images/state_wise_unemployment.png)

![Monthly Unemployment Trend](../images/monthly_unemployment_trend.png)

![COVID-19 Impact](../images/covid_impact_comparison.png)