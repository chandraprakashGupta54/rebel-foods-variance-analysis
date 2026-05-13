# =========================================================
# IMPORT LIBRARIES
# =========================================================
import streamlit as st
import pandas as pd
import plotly.express as px


# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Kitchen PNL Dashboard",
    layout="wide"
)

st.title("Kitchen Level PNL  & VARIANCE Level PNL  ")


# =========================================================
# LOAD DATA
# =========================================================

df = pd.read_excel(
    r"C:/Users/Surya/Desktop/rebel_foods_dashboard/Data/Kittchen PNL Data.xlsx"
)
# =========================================================
# CREATE VARIANCE BUCKET COLUMN
# =========================================================

def variance_category(x):

    if x < 15000:
        return 'Low Variance'

    elif x < 25000:
        return 'Medium Variance'

    else:
        return 'High Variance'


df['VARIANCE_BUCKET'] = df['VARIANCE'].apply(variance_category)

# =========================================================
# SIDEBAR FILTERS
# =========================================================
st.sidebar.header("Filters")


month_filter = st.sidebar.multiselect(
    "Select Month",
    options=df["MONTH"].unique(),
    default=df["MONTH"].unique()
)

city_filter = st.sidebar.multiselect(
    "Select City",
    options=df["CITY"].unique(),
    default=df["CITY"].unique()
)

store_filter = st.sidebar.multiselect(
    "Select Store",
    options=df["STORE"].unique(),
    default=df["STORE"].unique()
)
revenue_filter = st.sidebar.multiselect(
    "Revenue Cohort",
    options=df["REVENUE COHORT"].unique(),
    default=df["REVENUE COHORT"].unique()
)
variance_filter = st.sidebar.multiselect(
    "Variance Bucket",
    options=df['VARIANCE_BUCKET'].unique(),
    default=df['VARIANCE_BUCKET'].unique()
)
# =========================================================
# FILTER DATA
# =========================================================
filtered_df = df[
    (df["MONTH"].isin(month_filter)) &
    (df["CITY"].isin(city_filter)) &
    (df["STORE"].isin(store_filter))&
    (df["REVENUE COHORT"].isin(revenue_filter))&
    (df["VARIANCE_BUCKET"].isin(variance_filter))
]


# =========================================================
# CREATE TABS
# =========================================================
tab1, tab2, tab3 = st.tabs([
    "Overview",
    "Store Analysis",
    "Variance Analysis"
])


# =========================================================
# TAB 1 : OVERVIEW
# =========================================================
with tab1:

    # -----------------------------------------------------
    # KPI CARDS
    # -----------------------------------------------------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"{filtered_df['NET REVENUE'].sum():,.0f}"
    )

    col2.metric(
        "Total Orders",
        f"{filtered_df['ORDER COUNT'].sum():,.0f}"
    )

    col3.metric(
        "Average EBITDA",
        f"{filtered_df['KITCHEN EBITDA'].mean():,.2f}"
    )

    col4.metric(
        "Average Gross Margin",
        f"{filtered_df['GROSS MARGIN'].mean():,.2f}"
    )

    st.divider()

    # -----------------------------------------------------
    # MONTHLY REVENUE TREND
    # -----------------------------------------------------
    month_order = [
    "Oct-2023",
    "Nov-2023",
    "Dec-2023",
    "Jan-2024",
    "Feb-2024",
    "Mar-2024"
                ]

    filtered_df["MONTH"] = pd.Categorical(
    filtered_df["MONTH"],
    categories=month_order,
    ordered=True
    )

    monthly_rev = (
        filtered_df.groupby("MONTH")["NET REVENUE"]
        .sum()
        .reset_index()
    )

    fig1 = px.line(
        monthly_rev,
        x="MONTH",
        y="NET REVENUE",
        title="Monthly Revenue Trend",
        markers=True
    )

    st.plotly_chart(fig1, use_container_width=True)

    # -----------------------------------------------------
    # REVENUE BY CITY
    # -----------------------------------------------------
    city_rev = (
        filtered_df.groupby("CITY")["NET REVENUE"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        city_rev,
        x="CITY",
        y="NET REVENUE",
        title="Revenue By City",
        text_auto=True
    )

    st.plotly_chart(fig2, use_container_width=True)

    # -----------------------------------------------------
    # EBITDA BY CITY
    # -----------------------------------------------------
    ebitda_city = (
        filtered_df.groupby("CITY")["KITCHEN EBITDA"]
        .mean()
        .reset_index()
    )

    fig3 = px.bar(
        ebitda_city,
        x="CITY",
        y="KITCHEN EBITDA",
        title="Average EBITDA By City",
        text_auto=True
    )

    st.plotly_chart(fig3, use_container_width=True)


# =========================================================
# TAB 2 : STORE ANALYSIS
# =========================================================
with tab2:
   

    # -----------------------------------------------------
    # TOP 10 STORES
    # -----------------------------------------------------
    top_stores = (
        filtered_df.groupby("STORE")["NET REVENUE"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig4 = px.bar(
        top_stores,
        x="NET REVENUE",
        y="STORE",
        orientation="h",
        title="Top 10 Stores By Revenue",
        text_auto=True
    )

    st.plotly_chart(fig4, use_container_width=True)

    # -----------------------------------------------------
    # REVENUE VS EBITDA
    # -----------------------------------------------------
    fig5 = px.scatter(
        filtered_df,
        x="NET REVENUE",
        y="KITCHEN EBITDA",
        color="CITY",
        hover_data=["STORE"],
        title="Revenue vs EBITDA"
    )

    st.plotly_chart(fig5, use_container_width=True)

    # -----------------------------------------------------
    # FILTERED DATA TABLE
    # -----------------------------------------------------
    st.subheader("Filtered Data")
    csv = filtered_df.to_csv(index=False)

    st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_data.csv",
    mime="text/csv"
)

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


# tab 3

with tab3:

    st.subheader("Variance Analysis Dashboard")

    # =====================================================
    # KPI CARDS
    # =====================================================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Variance",
        f"{filtered_df['VARIANCE'].mean():,.2f}"
    )

    col2.metric(
        "Highest Variance",
        f"{filtered_df['VARIANCE'].max():,.2f}"
    )

    col3.metric(
        "Total Stores",
        filtered_df['STORE'].nunique()
    )

    st.divider()

    # =====================================================
    # AVERAGE VARIANCE BY REVENUE COHORT
    # =====================================================

    variance_summary = (
        filtered_df.groupby('REVENUE COHORT')['VARIANCE']
        .mean()
        .reset_index()
    )

    fig6 = px.bar(
        variance_summary,
        x='REVENUE COHORT',
        y='VARIANCE',
        title='Average Variance by Revenue Cohort',
        text_auto=True
    )

    st.plotly_chart(fig6, use_container_width=True)

    # =====================================================
    # STORE COUNT BY VARIANCE BUCKET
    # =====================================================

    store_count = (
        filtered_df.groupby(['MONTH', 'VARIANCE_BUCKET'])['STORE']
        .nunique()
        .reset_index()
    )

    fig7 = px.bar(
        store_count,
        x='MONTH',
        y='STORE',
        color='VARIANCE_BUCKET',
        barmode='group',
        title='Store Count by Variance Bucket'
    )

    st.plotly_chart(fig7, use_container_width=True)

    # =====================================================
    # PIVOT TABLE
    # =====================================================

    pivot_table = pd.pivot_table(
        filtered_df,
        values='STORE',
        index='MONTH',
        columns='VARIANCE_BUCKET',
        aggfunc='nunique'
    )

    st.subheader("Variance Summary Table")

    st.dataframe(
        pivot_table,
        use_container_width=True
    )
    st.info(
    "Most stores fall under medium variance category, while high variance stores increased during Jan-Feb 2024."
)