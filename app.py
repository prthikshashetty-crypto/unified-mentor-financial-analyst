
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Bank Customer Engagement & Retention",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Bank Customer Engagement & Retention")
st.subheader("Financial Analyst Project | Unified Mentor")

st.write(
    "An interactive dashboard to analyse customer "
    "engagement, product adoption and retention."
)

st.divider()

st.sidebar.header("Project Navigation")
st.sidebar.info(
    "Upload your project dataset to begin the analysis."
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Customer Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is None:
    st.info("Please upload your customer dataset (CSV or Excel).")
    st.markdown("""
    ### About this project
    This dashboard analyses:
    - Customer engagement behaviour
    - Product adoption and usage
    - Customer retention patterns
    - Customer balance information

    **Objective:** Identify customer behaviour patterns
    that can help improve customer retention.
    """)
    st.stop()

try:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    df.columns = df.columns.astype(str).str.strip()
    df = df.dropna(how="all")

except Exception as e:
    st.error(f"Unable to read the dataset: {e}")
    st.stop()

st.success("Dataset uploaded successfully!")

# Main metrics
st.header("1. Customer Data Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", f"{len(df):,}")
col2.metric("Total Columns", len(df.columns))
col3.metric(
    "Missing Values",
    f"{df.isna().sum().sum():,}"
)

st.subheader("Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)

# Data analysis
numeric_columns = df.select_dtypes(
    include="number"
).columns.tolist()

categorical_columns = df.select_dtypes(
    exclude="number"
).columns.tolist()

tab1, tab2, tab3, tab4 = st.tabs([
    "Engagement Analysis",
    "Retention Analysis",
    "Product & Balance Analysis",
    "Data Insights"
])

with tab1:
    st.header("2. Customer Engagement Analysis")

    if numeric_columns:
        engagement_col = st.selectbox(
            "Select an engagement-related numeric column",
            numeric_columns,
            key="engagement"
        )

        st.metric(
            "Average Value",
            round(df[engagement_col].mean(), 2)
        )

        st.bar_chart(
            df[engagement_col].value_counts().sort_index()
        )
    else:
        st.warning("No numeric columns available.")

with tab2:
    st.header("3. Customer Retention Analysis")

    if categorical_columns:
        retention_col = st.selectbox(
            "Select the customer retention or churn column",
            categorical_columns,
            key="retention"
        )

        retention_data = df[retention_col].fillna(
            "Missing"
        ).value_counts()

        st.subheader("Customer Retention Distribution")
        st.bar_chart(retention_data)

        st.dataframe(
            retention_data.rename("Customer Count")
        )
    else:
        st.warning("No categorical columns available.")

with tab3:
    st.header("4. Product & Balance Analysis")

    if numeric_columns:
        selected_columns = st.multiselect(
            "Select product usage, product count or balance columns",
            numeric_columns
        )

        if selected_columns:
            st.dataframe(
                df[selected_columns].describe(),
                use_container_width=True
            )

            st.bar_chart(df[selected_columns])
        else:
            st.info("Select columns to view their analysis.")
    else:
        st.warning("No numeric columns available.")

with tab4:
    st.header("5. Data Insights")

    st.subheader("Missing Value Analysis")

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if not missing.empty:
        st.bar_chart(missing)
    else:
        st.success("No missing values found.")

    st.subheader("Statistical Summary")
    st.dataframe(
        df.describe(include="all").fillna(""),
        use_container_width=True
    )

    st.subheader("Correlation Analysis")

    if len(numeric_columns) >= 2:
        correlation = df[numeric_columns].corr()
        st.dataframe(
            correlation.style.format("{:.2f}"),
            use_container_width=True
        )
    else:
        st.info("At least two numeric columns are required.")

st.divider()

st.subheader("Project Conclusion")

st.write(
    "This dashboard provides an overview of customer "
    "engagement, product usage and retention patterns. "
    "The analysis can support data-driven customer "
    "retention strategies."
)

st.caption("Developed as part of the Unified Mentor Financial Analyst Project.")
