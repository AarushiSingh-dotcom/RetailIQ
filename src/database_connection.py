
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

password = getpass("Enter your MySQL password: ")

url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="business_intelligence"
)

engine = create_engine(url)

with engine.connect() as connection:
    connection.execute(text("SELECT 1"))
    print("MySQL connected successfully!")

import pandas as pd
from pathlib import Path

# Locate the cleaned dataset
project_dir = Path(__file__).resolve().parent.parent

file_path = project_dir / "data/processed/cleaned_retail.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Convert invoice dates
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Dataset loaded successfully!")
print("Total records:", len(df))

# Import data into MySQL
with engine.begin() as connection:

    count = connection.execute(
        text("SELECT COUNT(*) FROM retail_transactions")
    ).scalar()

    if count == 0:
        print("Importing data into MySQL...")

        df.to_sql(
            name="retail_transactions",
            con=connection,
            if_exists="append",
            index=False,
            chunksize=5000
        )

        print("Data imported successfully!")

    else:
        print("Table already contains data. Import skipped.")