import pandas as pd
import plotly.express as px
import streamlit as st


def sales_by_category_chart(df):

    sales_by_category = (
        df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        sales_by_category,
        x="Category",
        y="Sales",
        color="Category",
        title="Total Sales by Category"
    )

    st.plotly_chart(fig, use_container_width=True)


def sales_by_region_chart(df):

    sales_by_region = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        sales_by_region,
        names="Region",
        values="Sales",
        title="Sales Distribution by Region"
    )

    st.plotly_chart(fig, use_container_width=True)

def monthly_sales_chart(df):

    monthly_sales = df.copy()

    monthly_sales["Order Date"] = pd.to_datetime(
        monthly_sales["Order Date"]
    )

    monthly_sales = (
        monthly_sales
        .groupby(
            monthly_sales["Order Date"].dt.to_period("M")
        )["Sales"]
        .sum()
        .reset_index()
    )

    monthly_sales["Order Date"] = (
        monthly_sales["Order Date"]
        .astype(str)
    )

    fig = px.line(
        monthly_sales,
        x="Order Date",
        y="Sales",
        title="Monthly Sales Trend",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)