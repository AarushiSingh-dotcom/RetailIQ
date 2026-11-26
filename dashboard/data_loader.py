
import pandas as pd
import streamlit as st

from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

GBP_TO_INR = 110.0


# MYSQL DATABASE CONNECTION

@st.cache_resource
def get_engine():

    config = st.secrets["mysql"]

    url = URL.create(
        drivername="mysql+pymysql",
        username=config["user"],
        password=config["password"],
        host=config["host"],
        port=int(config["port"]),
        database=config["database"]
    )

    return create_engine(
        url,
        pool_pre_ping=True
    )


# LOAD SALES DATA

@st.cache_data(ttl=300)
def load_retail_data(demo_mode: bool = False):
    if demo_mode:
        source = "Demo transaction file"
        df = pd.read_csv(
            DATA_DIR / "cleaned_retail.csv.gz",
            dtype={"InvoiceNo": str, "StockCode": str},
        )
    else:
        source = "MySQL retail_transactions table"
        with get_engine().connect() as connection:
            df = pd.read_sql(text("SELECT * FROM retail_transactions"), connection)

    if df.empty:
        raise ValueError(f"{source} is empty.")

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"]
    )

    df["Revenue"] = df["Revenue"] * GBP_TO_INR

    df["UnitPrice"] = df["UnitPrice"] * GBP_TO_INR

    return df


# LOAD AI FORECAST

@st.cache_data
def load_forecast():

    df = pd.read_csv(
        DATA_DIR / "sales_forecast.csv"
    )

    df["Date"] = pd.to_datetime(df["Date"])

    df["Predicted_Revenue"] *= GBP_TO_INR

    return df


# LOAD CUSTOMER SEGMENTATION

@st.cache_data
def load_customers():

    df = pd.read_csv(
        DATA_DIR / "customer_segments.csv"
    )

    df["Monetary"] *= GBP_TO_INR

    return df


# LOAD HISTORICAL DAILY SALES

@st.cache_data
def load_daily_sales():

    df = pd.read_csv(
        DATA_DIR / "daily_sales.csv"
    )

    df["Date"] = pd.to_datetime(df["Date"])

    df["Revenue"] *= GBP_TO_INR

    return df


# INDIAN CURRENCY FORMATTING

def format_inr(value):

    if abs(value) >= 10000000:

        return f"₹{value / 10000000:,.2f} Cr"

    elif abs(value) >= 100000:

        return f"₹{value / 100000:,.2f} L"

    else:

        return f"₹{value:,.2f}"


# COUNTRY FILTER

def get_countries(df):

    countries = set(
        df["Country"].dropna().unique()
    )

    countries.add("India")

    return ["All Countries"] + sorted(countries)
