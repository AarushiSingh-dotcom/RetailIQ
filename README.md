
# RetailIQ

### AI-Powered Business Intelligence & Predictive Analytics System

RetailIQ is an end-to-end business intelligence platform that transforms retail transaction data into actionable business insights using data analytics, machine learning, SQL and interactive visualizations.

## Key Features

- Interactive business intelligence dashboard
- Revenue and sales performance analysis
- MySQL database integration
- 30-day sales forecasting using Random Forest
- Customer segmentation using RFM and K-Means clustering
- Product and market performance analysis
- Automated rule-based business recommendations
- Country and date range filters
- Indian Rupee currency conversion
- Report previews and downloadable CSV reports
- Modern dark-themed user interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing |
| NumPy | Numerical computation |
| MySQL | Database management |
| SQLAlchemy | Database connectivity |
| Scikit-learn | Machine learning |
| Streamlit | Dashboard development |
| Plotly | Interactive visualizations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data analysis |
| CSS | User interface styling |

## Business Results

| Metric | Value |
|---|---|
| Total Revenue | INR 117.06 Crore |
| Total Orders | 19,962 |
| Total Customers | 4,338 |
| Units Sold | 5,572,420 |
| Average Order Value | INR 58,643.03 |

Revenue represents positive sales excluding returns and cancellations.

Currency conversion uses a fixed demonstration rate of GBP 1 = INR 110.

## Machine Learning Models

### Sales Forecasting

- Random Forest Regressor
- Historical sales analysis
- Lag features and rolling averages
- Chronological training and testing
- 30-day revenue forecasting

### Customer Segmentation

- RFM analysis
- Recency, Frequency and Monetary features
- Feature scaling
- K-Means clustering

Customer segments:

- Premium Customers
- Regular Customers
- Growth Customers
- Inactive Customers

## Dashboard Modules

1. Business Overview
2. Sales Analytics
3. AI Forecast
4. Customers
5. Products
6. Reports

## Project Structure

    business-intelligence-project/
    ├── .streamlit/
    ├── dashboard/
    │   ├── app.py
    │   ├── data_loader.py
    │   └── style.css
    ├── data/
    │   ├── raw/
    │   └── processed/
    ├── database/
    ├── models/
    ├── notebooks/
    ├── src/
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Installation

Create a virtual environment and install dependencies:

    python -m venv venv
    python -m pip install -r requirements.txt

Create the MySQL database using database/schema.sql.

Run the preprocessing notebooks and import the cleaned dataset using src/database_connection.py.

Run the forecasting and segmentation notebooks to generate the required model outputs.

Configure MySQL credentials in .streamlit/secrets.toml.

Never commit database credentials to GitHub.

## Run the Application

    python -m streamlit run dashboard/app.py

## Dataset

UCI Machine Learning Repository - Online Retail Dataset

https://archive.ics.uci.edu/dataset/352/online+retail

The dataset contains historical retail transactions from December 2010 to December 2011.

## Limitations

- Forecasts are based on historical retail data.
- Currency conversion uses a fixed demonstration rate.
- India is available as a filter but has no original transaction records.
- Machine learning outputs require regeneration when the dataset changes.
- Business recommendations are rule-based.

## Future Enhancements

- Real-time currency conversion
- Automated model retraining
- Live sales data integration
- Cloud deployment
- Advanced demand forecasting
- Role-based authentication

## Author

Arushi Singh

B.Tech Computer Science and Engineering

GD Goenka University

## Project Status

Core development completed | Running locally
