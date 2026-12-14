
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Unemployment Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/processed/unemployment_india_cleaned.csv"
    )

    df["Date"] = pd.to_datetime(df["Date"])

    return df


df = load_data()

# ==========================================
# 3. DASHBOARD TITLE
# ==========================================

st.title("📊 Indian Unemployment Analysis Dashboard")

st.markdown(
    "Explore unemployment trends across Indian states and regions."
)

st.divider()

# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Filters")

# State filter
states = sorted(df["Region"].dropna().unique())

selected_states = st.sidebar.multiselect(
    "Select States",
    states,
    default=states
)

# Area filter
areas = sorted(df["Area"].dropna().unique())

selected_area = st.sidebar.multiselect(
    "Select Area",
    areas,
    default=areas
)

# Date filter
st.sidebar.subheader("Date Filter")

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Handle incomplete date selection
if isinstance(date_range, (tuple, list)):

    if len(date_range) == 2:
        start_date, end_date = date_range

    elif len(date_range) == 1:
        start_date = date_range[0]
        end_date = max_date

    else:
        start_date = min_date
        end_date = max_date

else:
    start_date = date_range
    end_date = date_range

# ==========================================
# 5. FILTER DATA
# ==========================================

filtered_df = df[
    (df["Region"].isin(selected_states)) &
    (df["Area"].isin(selected_area)) &
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
].copy()

# ==========================================
# 6. CHECK FILTERED DATA
# ==========================================

if filtered_df.empty:

    st.warning(
        "No data available for the selected filters. "
        "Please change your selection."
    )

else:

    # ======================================
    # 7. KEY STATISTICS / KPI CARDS
    # ======================================

    st.subheader("Key Statistics")

    col1, col2, col3, col4 = st.columns(4)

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

    col4.metric(
        "Total Records",
        f"{len(filtered_df):,}"
    )

    # ======================================
    # 8. DOWNLOAD FILTERED DATASET
    # ======================================

    st.sidebar.subheader("Download Data")

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.sidebar.download_button(
        label="📥 Download Filtered CSV",
        data=csv_data,
        file_name="filtered_unemployment_data.csv",
        mime="text/csv"
    )

    # ======================================
    # 9. STATE-WISE UNEMPLOYMENT ANALYSIS
    # ======================================

    st.divider()

    st.subheader("State-wise Unemployment Rate")

    state_data = (
        filtered_df.groupby("Region")[
            "Estimated Unemployment Rate (%)"
        ]
        .mean()
        .reset_index()
        .sort_values(
            "Estimated Unemployment Rate (%)",
            ascending=True
        )
    )

    fig1 = px.bar(
        state_data,
        x="Estimated Unemployment Rate (%)",
        y="Region",
        orientation="h",
        color="Estimated Unemployment Rate (%)",
        title="Average Unemployment Rate by State",
        text_auto=".2f",
        color_continuous_scale="Blues"
    )

    fig1.update_layout(
        yaxis_title="State",
        xaxis_title="Unemployment Rate (%)",
        yaxis={"categoryorder": "total ascending"},
        height=800
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # ======================================
    # 10. MONTHLY UNEMPLOYMENT TREND
    # ======================================

    st.divider()

    st.subheader("Monthly Unemployment Trend")

    filtered_df["Month"] = (
        filtered_df["Date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_data = (
        filtered_df.groupby("Month")[
            "Estimated Unemployment Rate (%)"
        ]
        .mean()
        .reset_index()
        .sort_values("Month")
    )

    fig2 = px.line(
        monthly_data,
        x="Month",
        y="Estimated Unemployment Rate (%)",
        markers=True,
        title="Monthly Unemployment Trend",
        text="Estimated Unemployment Rate (%)"
    )

    fig2.update_layout(
        xaxis_title="Month",
        yaxis_title="Unemployment Rate (%)"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # ======================================
    # 11. RURAL VS URBAN COMPARISON
    # ======================================

    st.divider()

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

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    # ======================================
    # 12. DATASET PREVIEW
    # ======================================

    st.divider()

    with st.expander("📂 View Filtered Dataset"):

        st.write(
            f"Total Records: {len(filtered_df)}"
        )

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.caption(
    "Indian Unemployment Analysis | "
    "CodeAlpha Data Science Internship Project"
)
