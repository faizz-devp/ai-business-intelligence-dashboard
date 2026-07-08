import streamlit as st
import pandas as pd

from utils.charts import (
    sales_by_category_chart,
    sales_by_region_chart,
    monthly_sales_chart
)

from utils.ai import generate_business_insights

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="AI Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------------------------------
# Title
# -------------------------------------------------
st.title("📊 AI Business Intelligence Dashboard")

st.markdown("""
Upload your business dataset and receive interactive dashboards,
key performance indicators, and AI-powered executive insights in seconds.
""")

st.divider()

# -------------------------------------------------
# File Upload
# -------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload your CSV or Excel dataset",
    type=["csv", "xlsx"]
)

# -------------------------------------------------
# Main Application
# -------------------------------------------------
if uploaded_file is not None:

    # Read Dataset
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file, encoding="latin1")
    else:
        df = pd.read_excel(uploaded_file)

    # -------------------------------------------------
    # Sidebar Filters
    # -------------------------------------------------
    st.sidebar.header("📌 Filters")

    selected_region = st.sidebar.selectbox(
        "Region",
        ["All"] + sorted(df["Region"].unique().tolist())
    )

    selected_category = st.sidebar.selectbox(
        "Category",
        ["All"] + sorted(df["Category"].unique().tolist())
    )

    # -------------------------------------------------
    # Apply Filters
    # -------------------------------------------------
    filtered_df = df.copy()

    if selected_region != "All":
        filtered_df = filtered_df[
            filtered_df["Region"] == selected_region
        ]

    if selected_category != "All":
        filtered_df = filtered_df[
            filtered_df["Category"] == selected_category
        ]

    st.success("✅ Dataset uploaded successfully!")

    # -------------------------------------------------
    # Dataset Summary
    # -------------------------------------------------
    st.subheader("📋 Dataset Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Rows", filtered_df.shape[0])

    with col2:
        st.metric("Columns", filtered_df.shape[1])

    with col3:
        st.metric(
            "Missing Values",
            int(filtered_df.isnull().sum().sum())
        )

    with col4:
        st.metric(
            "Duplicate Rows",
            int(filtered_df.duplicated().sum())
        )

    # -------------------------------------------------
    # Business KPIs
    # -------------------------------------------------
    st.subheader("📈 Business KPIs")

    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Profit"].sum()
    total_orders = filtered_df["Order ID"].nunique()

    avg_order_value = (
        total_sales / total_orders
        if total_orders > 0
        else 0
    )

    profit_margin = (
        (total_profit / total_sales) * 100
        if total_sales > 0
        else 0
    )

    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

    with kpi1:
        st.metric(
            "💰 Total Sales",
            f"${total_sales:,.2f}"
        )

    with kpi2:
        st.metric(
            "📈 Total Profit",
            f"${total_profit:,.2f}"
        )

    with kpi3:
        st.metric(
            "🛒 Total Orders",
            total_orders
        )

    with kpi4:
        st.metric(
            "💵 Avg Order Value",
            f"${avg_order_value:,.2f}"
        )

    with kpi5:
        st.metric(
            "📊 Profit Margin",
            f"{profit_margin:.2f}%"
        )

    # -------------------------------------------------
    # Charts
    # -------------------------------------------------
    st.subheader("📊 Sales by Category")
    sales_by_category_chart(filtered_df)

    st.subheader("🥧 Sales by Region")
    sales_by_region_chart(filtered_df)

    st.subheader("📈 Monthly Sales Trend")
    monthly_sales_chart(filtered_df)

    # -------------------------------------------------
    # AI Business Consultant
    # -------------------------------------------------
    st.divider()

    st.subheader("🤖 AI Business Consultant")

    if st.button("Generate AI Business Insights"):

        summary = f"""
Business Summary

Total Sales: ${total_sales:,.2f}
Total Profit: ${total_profit:,.2f}
Profit Margin: {profit_margin:.2f}%

Total Orders: {total_orders}
Average Order Value: ${avg_order_value:,.2f}

Rows: {filtered_df.shape[0]}
Columns: {filtered_df.shape[1]}

Regions:
{', '.join(filtered_df['Region'].unique())}

Categories:
{', '.join(filtered_df['Category'].unique())}
"""

        try:

            with st.spinner(
                "🤖 AI Consultant is reviewing your business...\n\nPlease wait a few seconds."
            ):

                insights = generate_business_insights(summary)

            st.success(
                "✅ AI Business Analysis Completed Successfully!"
            )

            st.markdown("## 🤖 AI Business Report")

            st.markdown(insights)

            st.download_button(
                label="📥 Download Business Report",
                data=insights,
                file_name="AI_Business_Report.md",
                mime="text/markdown"
            )

        except Exception as e:

            st.error("❌ Unable to generate AI insights.")

            st.exception(e)

    # -------------------------------------------------
    # Dataset Preview
    # -------------------------------------------------
    st.divider()

    st.subheader("📄 Dataset Preview")

    st.dataframe(filtered_df)

    # -------------------------------------------------
    # Footer
    # -------------------------------------------------
    st.divider()

    st.caption(
        "Built with ❤️ using Python, Streamlit, Plotly and Google Gemini."
    )

# -------------------------------------------------
# No File Uploaded
# -------------------------------------------------
else:

    st.info("""
👋 Welcome!

Upload a CSV or Excel dataset to generate:

• 📊 Interactive Dashboard

• 📈 Business KPIs

• 🤖 AI Business Report

• 💡 Strategic Recommendations
""")