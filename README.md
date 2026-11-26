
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

## Business Results in CSV Demo Mode

| Metric | Value |
|---|---|
| Total Revenue | INR 117.06 Crore |
| Total Orders | 19,960 |
| Total Customers | 4,338 |
| Units Sold | 5,572,420 |
| Average Order Value | INR 58,648.91 |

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

## Run locally

Use Python 3.13. From the repository root:

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

For the existing MySQL database, set the following in `.streamlit/secrets.toml`.
Use a MySQL account with read access to `retail_transactions`.

```toml
demo_mode = false

[mysql]
host = "localhost"
port = 3306
database = "business_intelligence"
user = "your_mysql_user"
password = "your_mysql_password"
```

For a fresh MySQL setup only, create the empty database and table with
`database/schema.sql`, unpack the bundled CSV with
`gzip -dc data/processed/cleaned_retail.csv.gz > data/processed/cleaned_retail.csv`,
and import using `src/database_connection.py` (prompts for the local MySQL root password).

To use the bundled data locally, set `demo_mode = true` at the top of the same
secrets file. The CSV demo requires no database credentials. Keep the secrets
file outside Git in both modes.

```sh
python -m streamlit run dashboard/app.py
```

## Deploy to Streamlit Community Cloud

[Open the public RetailIQ demo](https://retailiq-aarushisingh.streamlit.app/)

Create an app using repository `AarushiSingh-dotcom/RetailIQ`, branch
`main`, and main file `dashboard/app.py`. In Advanced settings, select
Python 3.13 and enter only the following in Secrets before deploying:

```toml
demo_mode = true
```

The app should show **CSV Demo Mode** in the sidebar. Community Cloud
reads `requirements.txt` and the versioned transaction and ML output files
from the repository. [Streamlit deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)

## Dataset and attribution

Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository.
[DOI 10.24432/C5BW33](https://doi.org/10.24432/C5BW33) ·
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The source covers a UK-based online retailer from December 2010 through
December 2011. RetailIQ bundles a cleaned derivative with duplicate rows
removed and revenue and calendar fields added. The dashboard converts
monetary values from GBP to INR at a fixed demonstration rate of ₹110 per GBP.

## Limitations

- Forecasts cover the 30 days after the historical dataset ends.
- Forecast and RFM segmentation pages and report exports use precomputed outputs
  from the complete historical dataset. Country and date filters apply to the
  transaction views and sales report.
- India remains available as a filter and has zero records in this dataset.
- Updating the underlying data requires regenerating the ML outputs with the
  notebooks. For notebook work, also install `jupyter`, `matplotlib`, `seaborn`
  and `openpyxl`. Saved estimators use scikit-learn 1.9.1.
- Smart Business Insights uses rules based on the selected historical data.

## Future Enhancements

- Real-time currency conversion
- Automated model retraining
- Live sales data integration
- Advanced demand forecasting
- Role-based authentication

## Author

Arushi Singh

B.Tech Computer Science and Engineering

GD Goenka University
