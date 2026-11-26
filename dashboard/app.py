
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path

from data_loader import (
    load_retail_data,
    load_forecast,
    load_customers,
    load_daily_sales,
    format_inr,
    get_countries,
    GBP_TO_INR
)

# PAGE CONFIGURATION

st.set_page_config(
    page_title="RetailIQ | Business Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# LOAD CSS

css_path = Path(__file__).parent / "style.css"

st.markdown(
    f"<style>{css_path.read_text()}</style>",
    unsafe_allow_html=True
)

# COLOUR PALETTE

PURPLE = "#A78BFA"
BLUE = "#38BDF8"
GREEN = "#34D399"
PINK = "#FB7185"
BACKGROUND = "#0C1220"

SEGMENT_COLORS = {
    "Premium Customers": GREEN,
    "Regular Customers": PURPLE,
    "Growth Customers": BLUE,
    "Inactive Customers": PINK
}

# LOAD DATA

demo_mode = st.secrets.get("demo_mode", False)
if not isinstance(demo_mode, bool):
    st.error("Set demo_mode to true or false in Streamlit secrets.")
    st.stop()

df = load_retail_data(demo_mode)


# CHART STYLING

def style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=BACKGROUND,
        plot_bgcolor=BACKGROUND,
        font_color="#F8FAFC",
        height=height,
        margin=dict(l=20, r=20, t=55, b=20),
        legend_title_text="",
        hoverlabel=dict(
            bgcolor="#182235",
            font_color="#F8FAFC"
        )
    )

    return fig


def show_chart(fig, height=400):

    st.plotly_chart(
        style_chart(fig, height),
        width="stretch"
    )


def export_sales(data):

    return data.rename(columns={
        "Revenue": "Revenue_INR",
        "UnitPrice": "UnitPrice_INR"
    }).to_csv(index=False)


def export_customers(data):

    return data.rename(columns={
        "Monetary": "Monetary_INR"
    }).to_csv(index=False)


def export_forecast(data):

    return data.rename(columns={
        "Predicted_Revenue": "Predicted_Revenue_INR"
    }).to_csv(index=False)


# SIDEBAR

with st.sidebar:

    st.markdown(
        '<div class="brand">RetailIQ</div>',
        unsafe_allow_html=True
    )

    st.caption("Intelligence. Insights. Growth.")

    st.divider()

    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Sales Analytics",
            "AI Forecast",
            "Customers",
            "Products",
            "Reports"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("BUSINESS FILTERS")

    selected_country = st.selectbox(
        "Country",
        get_countries(df)
    )

    date_range = st.date_input(
        "Date Range",
        value=(
            df["InvoiceDate"].min().date(),
            df["InvoiceDate"].max().date()
        ),
        min_value=df["InvoiceDate"].min().date(),
        max_value=df["InvoiceDate"].max().date()
    )

    st.divider()

    st.caption("CURRENCY")

    st.markdown("🇮🇳 Indian Rupee (INR)")

    st.caption(
        f"Fixed demo rate: £1 = ₹{GBP_TO_INR:,.2f}"
    )

    st.divider()

    st.caption("SYSTEM STATUS")

    st.success("CSV Demo Mode" if demo_mode else "MySQL Connected")

    st.caption("Random Forest • Forecasting")
    st.caption("K-Means • Segmentation")

    st.divider()

    st.caption("RetailIQ v1.0")
    st.caption("AI-Powered Business Intelligence")


# APPLY FILTERS

filtered_df = df

if selected_country != "All Countries":

    filtered_df = filtered_df[
        filtered_df["Country"] == selected_country
    ]

if len(date_range) == 2:

    start_date = pd.Timestamp(date_range[0])
    end_date = pd.Timestamp(date_range[1])

    filtered_df = filtered_df[
        (filtered_df["InvoiceDate"] >= start_date)
        &
        (filtered_df["InvoiceDate"] <
         end_date + pd.Timedelta(days=1))
    ]


# EMPTY DATA HANDLING

if filtered_df.empty and page in [
    "Overview",
    "Sales Analytics",
    "Products"
]:

    st.title(page)

    st.warning(
        "No transactions are available for "
        "the selected country and date range."
    )

    if selected_country == "India":

        st.info(
            "India is available as a filter option, "
            "but the original dataset does not contain "
            "Indian transactions matching these filters."
        )

    st.stop()


# =====================================
# OVERVIEW PAGE
# =====================================

if page == "Overview":

    st.title("Business Overview")

    st.caption(
        "Your business performance at a glance."
    )

    revenue = filtered_df["Revenue"].sum()
    orders = filtered_df["InvoiceNo"].nunique()
    customers = filtered_df["CustomerID"].nunique()
    units = filtered_df["Quantity"].sum()

    aov = revenue / orders if orders else 0

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Total Revenue",
        format_inr(revenue)
    )

    c2.metric(
        "Total Orders",
        f"{orders:,}"
    )

    c3.metric(
        "Customers",
        f"{customers:,}"
    )

    c4.metric(
        "Units Sold",
        f"{units:,}"
    )

    c5.metric(
        "Average Order Value",
        format_inr(aov)
    )

    st.caption(
        "Revenue represents positive sales, "
        "excluding returns and cancellations."
    )

    st.divider()

    monthly = (
        filtered_df.groupby("YearMonth")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.area(
        monthly,
        x="YearMonth",
        y="Revenue",
        title="Monthly Revenue Performance",
        color_discrete_sequence=[PURPLE],
        labels={
            "YearMonth": "Month",
            "Revenue": "Revenue (₹)"
        }
    )

    fig.update_traces(
        line=dict(width=3),
        fillcolor="rgba(167,139,250,0.18)"
    )

    fig.update_yaxes(tickprefix="₹")

    show_chart(fig, 430)
        # AUTOMATED BUSINESS INSIGHTS

    st.divider()

    st.subheader("💡 Smart Business Insights")

    st.caption(
        "Automatically generated insights from your sales data."
    )

    top_country = (
        filtered_df.groupby("Country")["Revenue"]
        .sum()
        .idxmax()
    )

    top_product = (
        filtered_df.groupby("Description")["Revenue"]
        .sum()
        .idxmax()
    )

    best_month = monthly.loc[
        monthly["Revenue"].idxmax(), "YearMonth"
    ]

    best_day = (
        filtered_df.groupby("DayOfWeek")["Revenue"]
        .sum()
        .idxmax()
    )

    market_share = (
        filtered_df.groupby("Country")["Revenue"]
        .sum()
        .max() / revenue
    ) * 100

    insight1, insight2 = st.columns(2)

    with insight1:

        st.success(
            f"🌍 Leading Market: {top_country} "
            f"contributes {market_share:.1f}% "
            "of selected sales revenue."
        )

        st.info(
            f"📦 Best Performing Product: {top_product}"
        )

    with insight2:

        st.success(
            f"📈 Highest Revenue Month: {best_month}"
        )

        st.info(
            f"📅 Highest Revenue Day: {best_day}"
        )

    st.subheader("Business Recommendations")

    st.write(
        f"• Prioritise inventory availability for {top_product}."
    )

    st.write(
        f"• Consider targeted marketing campaigns in {top_country}."
    )

    st.write(
        f"• Review staffing and promotional opportunities on {best_day}."
    )

    if market_share > 70:

        st.warning(
            "Market concentration risk detected. "
            "Consider diversifying into other markets."
        )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        products = (
            filtered_df.groupby("Description")["Revenue"]
            .sum()
            .nlargest(8)
            .reset_index()
        )

        fig = px.bar(
            products,
            x="Revenue",
            y="Description",
            orientation="h",
            title="Top Revenue-Generating Products",
            color_discrete_sequence=[PURPLE],
            labels={
                "Revenue": "Revenue (₹)",
                "Description": "Product"
            }
        )

        fig.update_yaxes(
            categoryorder="total ascending"
        )

        fig.update_xaxes(tickprefix="₹")

        show_chart(fig, 450)

    with col2:

        markets = (
            filtered_df.groupby("Country")["Revenue"]
            .sum()
            .nlargest(8)
            .reset_index()
        )

        fig = px.bar(
            markets,
            x="Revenue",
            y="Country",
            orientation="h",
            title="Top Performing Markets",
            color_discrete_sequence=[BLUE],
            labels={"Revenue": "Revenue (₹)"}
        )

        fig.update_yaxes(
            categoryorder="total ascending"
        )

        fig.update_xaxes(tickprefix="₹")

        show_chart(fig, 450)

    st.subheader("Market Distribution")

    country_revenue = (
        filtered_df.groupby("Country")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.choropleth(
        country_revenue,
        locations="Country",
        locationmode="country names",
        color="Revenue",
        hover_name="Country",
        color_continuous_scale="Purples",
        labels={"Revenue": "Revenue (₹)"}
    )

    fig.update_geos(
        bgcolor=BACKGROUND,
        landcolor="#253047",
        oceancolor=BACKGROUND,
        showocean=True,
        showcountries=True,
        countrycolor="#475569"
    )

    show_chart(fig, 450)


# =====================================
# SALES ANALYTICS PAGE
# =====================================

elif page == "Sales Analytics":

    st.title("Sales Analytics")

    st.caption(
        "Explore purchasing patterns and revenue trends."
    )

    daily = (
        filtered_df.set_index("InvoiceDate")["Revenue"]
        .resample("D")
        .sum()
        .reset_index()
    )

    fig = px.line(
        daily,
        x="InvoiceDate",
        y="Revenue",
        title="Daily Revenue Trend",
        color_discrete_sequence=[PURPLE],
        labels={
            "InvoiceDate": "Date",
            "Revenue": "Revenue (₹)"
        }
    )

    fig.update_yaxes(tickprefix="₹")

    show_chart(fig, 450)

    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    weekday_sales = (
        filtered_df.groupby("DayOfWeek")["Revenue"]
        .sum()
        .reindex(days, fill_value=0)
        .reset_index()
    )

    fig = px.bar(
        weekday_sales,
        x="DayOfWeek",
        y="Revenue",
        title="Revenue by Day of the Week",
        color_discrete_sequence=[GREEN],
        labels={
            "DayOfWeek": "Day",
            "Revenue": "Revenue (₹)"
        }
    )

    fig.update_yaxes(tickprefix="₹")

    show_chart(fig)

    st.subheader("Transaction Details")

    st.dataframe(
        filtered_df.head(1000),
        width="stretch",
        hide_index=True,
        column_config={
            "Revenue": st.column_config.NumberColumn(
                "Revenue (₹)",
                format="₹%.2f"
            ),
            "UnitPrice": st.column_config.NumberColumn(
                "Unit Price (₹)",
                format="₹%.2f"
            )
        }
    )


# =====================================
# AI FORECAST PAGE
# =====================================

elif page == "AI Forecast":

    st.title("AI Sales Forecast")

    st.caption(
        "Predictive analytics powered by Random Forest."
    )

    st.info(
        "Forecasts are generated from the complete "
        "historical dataset. They predict the period "
        "following the historical data, not today's sales. "
        "Sidebar filters do not affect these predictions."
    )

    forecast = load_forecast()
    history = load_daily_sales()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Predicted 30-Day Revenue",
        format_inr(
            forecast["Predicted_Revenue"].sum()
        )
    )

    c2.metric(
        "Average Daily Forecast",
        format_inr(
            forecast["Predicted_Revenue"].mean()
        )
    )

    c3.metric(
        "Forecast Horizon",
        f"{len(forecast)} Days"
    )

    st.divider()

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=history["Date"].tail(60),
        y=history["Revenue"].tail(60),
        name="Historical Revenue",
        line=dict(
            color=BLUE,
            width=2
        )
    ))

    fig.add_trace(go.Scatter(
        x=forecast["Date"],
        y=forecast["Predicted_Revenue"],
        name="AI Forecast",
        line=dict(
            color=PURPLE,
            width=3,
            dash="dash"
        )
    ))

    fig.update_layout(
        title="30-Day AI Revenue Forecast",
        xaxis_title="Date",
        yaxis_title="Revenue (₹)"
    )

    fig.update_yaxes(tickprefix="₹")

    show_chart(fig, 520)

    st.subheader("Forecast Results")

    st.dataframe(
        forecast,
        width="stretch",
        hide_index=True,
        column_config={
            "Predicted_Revenue":
                st.column_config.NumberColumn(
                    "Predicted Revenue (₹)",
                    format="₹%.2f"
                )
        }
    )

    st.download_button(
        "Download AI Forecast",
        export_forecast(forecast),
        "retailiq_forecast_INR.csv",
        "text/csv"
    )


# =====================================
# CUSTOMER INTELLIGENCE PAGE
# =====================================

elif page == "Customers":

    st.title("Customer Intelligence")

    st.caption(
        "RFM analysis and K-Means customer segmentation."
    )

    st.info(
        "Customer segmentation uses the complete "
        "historical dataset, independent of sidebar filters."
    )

    rfm = load_customers()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Analysed Customers",
        f"{len(rfm):,}"
    )

    c2.metric(
        "Customer Segments",
        rfm["Segment"].nunique()
    )

    c3.metric(
        "Average Customer Spending",
        format_inr(rfm["Monetary"].mean())
    )

    counts = (
        rfm["Segment"]
        .value_counts()
        .rename_axis("Segment")
        .reset_index(name="Customers")
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            counts,
            names="Segment",
            values="Customers",
            hole=0.55,
            color="Segment",
            color_discrete_map=SEGMENT_COLORS,
            title="Customer Distribution"
        )

        fig.update_traces(
            textinfo="percent",
            textposition="inside"
        )

        show_chart(fig, 450)

    with col2:

        spending = (
            rfm.groupby("Segment")["Monetary"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            spending,
            x="Segment",
            y="Monetary",
            color="Segment",
            color_discrete_map=SEGMENT_COLORS,
            title="Revenue by Customer Segment",
            labels={
                "Monetary": "Revenue (₹)"
            }
        )

        fig.update_layout(showlegend=False)
        fig.update_yaxes(tickprefix="₹")

        show_chart(fig, 450)

    st.subheader("3D Customer Analysis")

    fig = px.scatter_3d(
        rfm,
        x="Recency",
        y="Frequency",
        z="Monetary",
        color="Segment",
        hover_data=["CustomerID"],
        color_discrete_map=SEGMENT_COLORS,
        title="Interactive Customer Segmentation",
        labels={
            "Recency": "Recency (Days)",
            "Frequency": "Frequency (Orders)",
            "Monetary": "Customer Spending (₹)"
        },
        opacity=0.7
    )

    show_chart(fig, 650)

    st.subheader("Customer Directory")

    selected_segment = st.selectbox(
        "Customer Segment",
        ["All Segments"] +
        sorted(rfm["Segment"].unique())
    )

    customer_view = rfm.copy()

    if selected_segment != "All Segments":

        customer_view = customer_view[
            customer_view["Segment"] == selected_segment
        ]

    st.dataframe(
        customer_view,
        width="stretch",
        hide_index=True,
        column_config={
            "Monetary": st.column_config.NumberColumn(
                "Customer Spending (₹)",
                format="₹%.2f"
            )
        }
    )

    st.download_button(
        "Download Customer Data",
        export_customers(customer_view),
        "retailiq_customers_INR.csv",
        "text/csv"
    )


# =====================================
# PRODUCT INTELLIGENCE PAGE
# =====================================

elif page == "Products":

    st.title("Product Intelligence")

    st.caption(
        "Identify your highest-performing products."
    )

    product_summary = (
        filtered_df.groupby("StockCode")
        .agg(
            Product=("Description", "first"),
            Units_Sold=("Quantity", "sum"),
            Revenue=("Revenue", "sum")
        )
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Unique Products",
        f"{len(product_summary):,}"
    )

    c2.metric(
        "Units Sold",
        f"{product_summary['Units_Sold'].sum():,}"
    )

    c3.metric(
        "Product Revenue",
        format_inr(product_summary["Revenue"].sum())
    )

    top_n = st.slider(
        "Number of Top Products",
        5,
        30,
        10
    )

    fig = px.bar(
        product_summary.head(top_n),
        x="Revenue",
        y="Product",
        orientation="h",
        title="Top Products by Revenue",
        color_discrete_sequence=[PURPLE],
        labels={"Revenue": "Revenue (₹)"}
    )

    fig.update_yaxes(
        categoryorder="total ascending"
    )

    fig.update_xaxes(tickprefix="₹")

    show_chart(fig, 550)

    st.subheader("Product Performance Report")

    st.dataframe(
        product_summary,
        width="stretch",
        hide_index=True,
        column_config={
            "Revenue": st.column_config.NumberColumn(
                "Revenue (₹)",
                format="₹%.2f"
            )
        }
    )

    st.download_button(
        "Download Product Report",
        product_summary.rename(columns={
            "Revenue": "Revenue_INR"
        }).to_csv(index=False),
        "retailiq_products_INR.csv",
        "text/csv"
    )


# =====================================
# REPORTS PAGE
# =====================================

elif page == "Reports":

    st.title("Business Reports")

    st.caption(
        "Preview and export business intelligence reports."
    )

    report_type = st.selectbox(
        "Select Report Type",
        [
            "Sales Performance",
            "Customer Segmentation",
            "AI Sales Forecast"
        ]
    )

    st.divider()

    if report_type == "Sales Performance":

        st.subheader("Sales Performance Report")

        if filtered_df.empty:
            st.warning("No transactions are available for the selected country and date range.")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Revenue",
            format_inr(filtered_df["Revenue"].sum())
        )

        c2.metric(
            "Total Orders",
            f"{filtered_df['InvoiceNo'].nunique():,}"
        )

        c3.metric(
            "Total Transactions",
            f"{len(filtered_df):,}"
        )

        st.dataframe(
            filtered_df.head(1000),
            width="stretch",
            hide_index=True,
            column_config={
                "Revenue": st.column_config.NumberColumn(
                    "Revenue (₹)",
                    format="₹%.2f"
                ),
                "UnitPrice": st.column_config.NumberColumn(
                    "Unit Price (₹)",
                    format="₹%.2f"
                )
            }
        )

        st.caption("Preview of the first 1,000 transactions.")

        st.download_button(
            "Download Sales Report",
            export_sales(filtered_df),
            "retailiq_sales_INR.csv",
            "text/csv"
        )

    elif report_type == "Customer Segmentation":

        st.subheader("Customer Segmentation Report")

        st.caption("Based on the complete historical dataset.")

        customers = load_customers()

        st.dataframe(
            customers,
            width="stretch",
            hide_index=True,
            column_config={
                "Monetary": st.column_config.NumberColumn(
                    "Customer Spending (₹)",
                    format="₹%.2f"
                )
            }
        )

        st.download_button(
            "Download Customer Report",
            export_customers(customers),
            "retailiq_customers_INR.csv",
            "text/csv"
        )

    elif report_type == "AI Sales Forecast":

        st.subheader("AI Sales Forecast Report")

        st.caption("Forecast based on the complete historical dataset.")

        forecast = load_forecast()

        st.dataframe(
            forecast,
            width="stretch",
            hide_index=True,
            column_config={
                "Predicted_Revenue":
                    st.column_config.NumberColumn(
                        "Predicted Revenue (₹)",
                        format="₹%.2f"
                    )
            }
        )

        st.download_button(
            "Download Forecast Report",
            export_forecast(forecast),
            "retailiq_forecast_INR.csv",
            "text/csv"
        )

# FOOTER

st.divider()

st.caption(
    "RetailIQ | AI-Powered Business Intelligence "
    "& Predictive Analytics System"
)
