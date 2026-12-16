# Indian Unemployment Analysis (2019–2020)

An end-to-end Data Science project that explores unemployment trends across Indian states using data analysis, visualization, and machine learning.

## Project Overview

This project analyzes unemployment patterns in India from May 2019 to June 2020. It explores state-wise unemployment, rural and urban employment differences, labour participation, and the impact of COVID-19.

The project also includes regression-based unemployment prediction experiments and an interactive Streamlit dashboard.

## Project Objectives

- Analyze unemployment trends across India.
- Compare rural and urban unemployment rates.
- Identify states with the highest and lowest unemployment.
- Study the impact of COVID-19 on unemployment.
- Explore relationships between employment and labour participation.
- Build regression models to estimate unemployment rates.
- Develop an interactive dashboard for data exploration.

## Key Features

- Data collection and cleaning.
- Exploratory Data Analysis (EDA).
- State-wise unemployment analysis.
- Rural vs Urban comparison.
- Correlation analysis.
- Monthly time-series analysis.
- COVID-19 impact analysis.
- Machine learning prediction experiments.
- Interactive Streamlit dashboard.
- Filtered dataset CSV download.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook
- Git and GitHub

## Dataset

**Dataset:** Unemployment in India (2019–2020)

The project uses two datasets:
- Unemployment in India.csv
- Unemployment_Rate_upto_11_2020.csv

The analysis uses cleaned observations covering May 2019 to June 2020.

## Key Analysis and Findings

### Rural vs Urban Analysis

- Average rural unemployment: 10.32%
- Average urban unemployment: 13.17%
- Urban unemployment was higher than rural unemployment in the analyzed dataset.

### COVID-19 Impact

- Average unemployment before the initial COVID-19 period: 9.51%
- Average unemployment during March–June 2020: 17.77%
- Increase: 8.26 percentage points.

### State-wise Analysis

The analysis identified states with the highest and lowest average unemployment rates and compared changes between February and April 2020.

### Correlation Analysis

- Unemployment vs Employment: -0.22
- Unemployment vs Labour Participation: 0.00
- Employment vs Labour Participation: 0.01

These values indicate weak or negligible linear relationships in this dataset.

## Machine Learning

Two regression experiments were implemented:

1. **Linear Regression:** Implemented using NumPy's least-squares method.
2. **Random Forest-style Ensemble:** A custom educational ensemble using 100 bootstrap-sampled decision stumps.

### Model Comparison

| Metric | Linear Regression | Random Forest-style |
|---|---:|---:|
| MAE | 13.3213 | 13.1887 |
| MSE | 372.7492 | 368.9544 |
| R² Score | -0.4337 | -0.4191 |

The Random Forest-style ensemble achieved slightly lower errors. However, both models had negative R² scores, indicating poor performance on the chronological test set.

**Note:** The second model is a simplified educational ensemble, not a full Random Forest implementation. Scikit-learn could not be used because Windows Application Control blocked its compiled components.

## Interactive Dashboard

The Streamlit dashboard provides:

- Average unemployment rate KPI.
- Average estimated employment KPI.
- Labour participation KPI.
- Total records KPI.
- State and area filters.
- Date range filter.
- State-wise unemployment chart.
- Monthly unemployment trend.
- Rural vs Urban comparison.
- Filtered dataset preview.
- CSV download functionality.

## Project Structure

```text
CodeAlpha_Unemployment_Analysis/
│
├── data/
│   ├── processed/
│   ├── Unemployment in India.csv
│   └── Unemployment_Rate_upto_11_2020.csv
│
├── dashboard/
│   ├── app.py
│   └── README.md
│
├── images/
│
├── reports/
│
├── 01_dataset_collection.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/vanshika-2105/-CodeAlpha_Unemployment_Analysis.git
cd -CodeAlpha_Unemployment_Analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Streamlit dashboard

```bash
python -m streamlit run dashboard/app.py
```

### 6. Open the Jupyter Notebook

```bash
python -m notebook
```

Open `01_dataset_collection.ipynb` to explore the analysis and prediction experiments.

## Project Reports

Detailed reports for individual analysis stages are available in the `reports/` directory.

Visualizations generated throughout the project are available in the `images/` directory.

## Limitations

- The dataset covers a relatively short historical period.
- The machine learning models are educational experiments and are not suitable for reliable real-world forecasting.
- Further feature engineering and more historical data would be required to improve predictive performance.

## Author

**Vanshika**

B.Tech – Data Science

Galgotias University

## Internship

Developed as part of the **CodeAlpha Data Science Virtual Internship**.