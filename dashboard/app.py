import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Unemployment Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/processed/unemployment_india_cleaned.csv"
    )
    df["Date"] = pd.to_datetime(df["Date"])
    return df

df = load_data()

# Dashboard title
st.title("📊 Indian Unemployment Analysis Dashboard")
st.markdown(
    "Explore unemployment trends across Indian states and regions."
)

# Sidebar filters
st.sidebar.header("Filters")

states = sorted(df["Region"].unique())

selected_states = st.sidebar.multiselect(
    "Select States",
    states,
    default=states
)

selected_area = st.sidebar.multiselect(
    "Select Area",
    sorted(df["Area"].dropna().unique()),
    default=sorted(df["Area"].dropna().unique())
)

filtered_df = df[
    (df["Region"].isin(selected_states)) &
    (df["Area"].isin(selected_area))
]

# KPI metrics
st.subheader("Key Statistics")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Unemployment Rate",
    f"{filtered_df['Estimated Unemployment Rate (%)'].mean():.2f}%"
)

col2.metric(
    "Average Employment",
    f"{filtered_df['Estimated Employed'].mean():,.0f}"
)

col3.metric(
    "Average Labour Participation",
    f"{filtered_df['Estimated Labour Participation Rate (%)'].mean():.2f}%"
)

# State-wise analysis
st.subheader("State-wise Unemployment Rate")

state_data = (
    filtered_df.groupby("Region")[
        "Estimated Unemployment Rate (%)"
    ]
    .mean()
    .reset_index()
    .sort_values(
        "Estimated Unemployment Rate (%)",
        ascending=False
    )
)

fig1 = px.bar(
    state_data,
    x="Region",
    y="Estimated Unemployment Rate (%)",
    color="Estimated Unemployment Rate (%)",
    title="Average Unemployment Rate by State"
)

st.plotly_chart(fig1, use_container_width=True)

# Monthly trend
st.subheader("Monthly Unemployment Trend")

filtered_df["Month"] = filtered_df["Date"].dt.to_period("M").astype(str)

monthly_data = (
    filtered_df.groupby("Month")[
        "Estimated Unemployment Rate (%)"
    ]
    .mean()
    .reset_index()
)

fig2 = px.line(
    monthly_data,
    x="Month",
    y="Estimated Unemployment Rate (%)",
    markers=True,
    title="Monthly Unemployment Trend"
)

st.plotly_chart(fig2, use_container_width=True)

# Raw data
with st.expander("View Dataset"):
    st.dataframe(filtered_df, use_container_width=True)
# Rural vs Urban Comparison
st.subheader("Rural vs Urban Unemployment Comparison")

area_data = (
    filtered_df.groupby("Area")[
        "Estimated Unemployment Rate (%)"
    ]
    .mean()
    .reset_index()
)

fig3 = px.bar(
    area_data,
    x="Area",
    y="Estimated Unemployment Rate (%)",
    color="Area",
    title="Average Unemployment: Rural vs Urban",
    text_auto=".2f"
)

st.plotly_chart(fig3, use_container_width=True)