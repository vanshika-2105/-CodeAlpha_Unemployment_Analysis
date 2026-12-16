# Indian Unemployment Analysis Dashboard

## Overview

An interactive dashboard built using Python, Streamlit, Pandas, and Plotly to explore unemployment trends across Indian states from 2019–2020.

## Features

- Average unemployment rate KPI
- Average estimated employment KPI
- Labour participation KPI
- Total records KPI
- State and Area filters
- Date range filter
- State-wise unemployment visualization
- Monthly unemployment trend
- Rural vs Urban comparison
- Filtered dataset preview
- Download filtered data as CSV

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly

## How to Run

1. Activate your virtual environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies from the project root:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Run the dashboard from the project root:

   ```powershell
   python -m streamlit run dashboard/app.py
   ```

## Dataset

The dashboard uses the cleaned dataset:

`data/processed/unemployment_india_cleaned.csv`

## Author

Vanshika