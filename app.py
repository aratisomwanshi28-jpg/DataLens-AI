import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="DataLens AI",
    page_icon="📊",
    layout="wide"
)

st.set_page_config(
    page_title="DataLens AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 DataLens AI")
st.caption("Smart Data Analysis • Visualization • Insights")
st.markdown("## Welcome to DataLens AI 👋")
st.write(
    "Upload your CSV or Excel dataset and explore "
    "your data with smart analysis, charts and insights."
)

st.divider()
st.sidebar.title("📊 DataLens AI")
st.sidebar.write("Your Data Analysis Assistant")

st.sidebar.divider()
st.sidebar.subheader("Navigation")

st.sidebar.info("Upload your dataset to get started.")
st.subheader("Ask Questions. Understand Your Data.")

st.write("Welcome to DataLens AI! Upload your dataset and explore your data easily.")

uploaded_file = st.file_uploader(
    "Upload your CSV or Excel file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("Dataset uploaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)
    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])

    st.subheader("Data Summary")
    st.write(df.describe())

    st.subheader("📊 Sales Analysis")

    if "Category" in df.columns and "Sales" in df.columns:
        category_sales = df.groupby("Category")["Sales"].sum().reset_index()

        fig = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            color="Category",
            title="Sales by Category"
        )
        st.plotly_chart(fig, width="stretch")

    if "City" in df.columns and "Sales" in df.columns:
        city_sales = df.groupby("City")["Sales"].sum().reset_index()

        fig2 = px.pie(
            city_sales,
            names="City",
            values="Sales",
            title="Sales by City"
        )
        st.plotly_chart(fig2, width="stretch")
        st.divider()
    st.subheader("🤖 Ask Questions to Your Data")

    question = st.text_input(
        "Ask a question about your dataset:",
        placeholder="Example: What is the total sales?"
    )

    if st.button("Get Answer"):
        q = question.lower()

        if "Sales" in df.columns and "total" in q:
            total = pd.to_numeric(
                df["Sales"], errors="coerce"
            ).sum()
            st.success(f"Total Sales: ₹{total:,.2f}")

        elif "City" in df.columns and "Sales" in df.columns and "city" in q:
            city_sales = df.groupby("City")["Sales"].sum()
            best_city = city_sales.idxmax()
            st.success(
                f"Highest sales city: {best_city} "
                f"(₹{city_sales.max():,.2f})"
            )

        elif "Category" in df.columns and "Profit" in df.columns:
            if "profit" in q or "profitable" in q:
                category_profit = df.groupby("Category")["Profit"].sum()
                best_category = category_profit.idxmax()
                st.success(
                    f"Most profitable category: {best_category}"
                )
            else:
                st.info("Try asking about total sales or city sales.")

        else:
            st.info(
                "Try: What is the total sales? "
                "Which city has highest sales?"
            )
            st.divider()
    st.subheader("🧹 Automatic Data Cleaning")

    st.write("Check missing values and duplicate rows.")

    missing = df.isnull().sum()
    duplicates = df.duplicated().sum()

    st.write("Missing Values in Each Column:")
    st.dataframe(missing.reset_index().rename(
        columns={"index": "Column", 0: "Missing Values"}
    ))

    col1, col2 = st.columns(2)
    col1.metric("Missing Values", int(missing.sum()))
    col2.metric("Duplicate Rows", int(duplicates))

    if st.button("Clean My Dataset"):
        cleaned_df = df.drop_duplicates().copy()

        for column in cleaned_df.columns:
            if cleaned_df[column].isnull().any():
                if pd.api.types.is_numeric_dtype(cleaned_df[column]):
                    median_value = cleaned_df[column].median()
                    cleaned_df[column] = cleaned_df[column].fillna(
                        median_value if pd.notna(median_value) else 0
                    )
                else:
                    mode_value = cleaned_df[column].mode()
                    cleaned_df[column] = cleaned_df[column].fillna(
                        mode_value.iloc[0] if not mode_value.empty else "Unknown"
                    )

        st.success("Dataset cleaned successfully!")

        st.write("Cleaned Dataset Preview:")
        st.dataframe(cleaned_df.head())

        csv_data = cleaned_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Cleaned CSV",
            data=csv_data,
            file_name="cleaned_dataset.csv",
            mime="text/csv"
        )
        st.divider()
    st.subheader("💡 Automatic Data Insights")

    if "Sales" in df.columns:
        sales = pd.to_numeric(df["Sales"], errors="coerce")

        st.metric("Average Sales", f"₹{sales.mean():,.2f}")

        if "Category" in df.columns:
            category_sales = (
                pd.DataFrame({"Category": df["Category"], "Sales": sales})
                .groupby("Category")["Sales"]
                .sum()
            )

            if not category_sales.empty:
                best_category = category_sales.idxmax()
                st.success(
                    f"🏆 Highest sales category: {best_category}"
                )

        if "City" in df.columns:
            city_sales = (
                pd.DataFrame({"City": df["City"], "Sales": sales})
                .groupby("City")["Sales"]
                .sum()
            )

            if not city_sales.empty:
                best_city = city_sales.idxmax()
                st.success(
                    f"📍 Highest sales city: {best_city}"
                )

        if "Profit" in df.columns and "Category" in df.columns:
            profit = pd.to_numeric(df["Profit"], errors="coerce")
            category_profit = (
                pd.DataFrame({
                    "Category": df["Category"],
                    "Profit": profit
                })
                .groupby("Category")["Profit"]
                .sum()
            )

            if not category_profit.empty:
                best_profit = category_profit.idxmax()
                st.info(
                    f"💰 Most profitable category: {best_profit}"
                )

    else:
        st.warning("Sales column not found in your dataset.")
        st.divider()
    st.subheader("📥 Export Analysis Report")

    if "Sales" in df.columns:
        report = pd.DataFrame({
            "Metric": ["Total Sales", "Average Sales", "Total Rows"],
            "Value": [
                pd.to_numeric(df["Sales"], errors="coerce").sum(),
                pd.to_numeric(df["Sales"], errors="coerce").mean(),
                len(df)
            ]
        })

        st.dataframe(report)

        st.download_button(
            "Download Analysis Report",
            data=report.to_csv(index=False).encode("utf-8"),
            file_name="DataLens_Analysis_Report.csv",
            mime="text/csv"
        )
        col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📦 Total Rows", len(df))

    with col2:
        st.metric("📊 Total Columns", len(df.columns))

    with col3:
        st.metric("💰 Total Sales",
                  f"₹{pd.to_numeric(df['Sales'], errors='coerce').sum():,.0f}"
                  if "Sales" in df.columns else "N/A")
        st.sidebar.success("Dataset Uploaded Successfully ✅")
    st.sidebar.write("📁 File:", uploaded_file.name)
    st.sidebar.write("📏 Rows:", len(df))
    st.sidebar.write("📊 Columns:", len(df.columns))
          