CREATE DATABASE IF NOT EXISTS business_intelligence;
USE business_intelligence;
SHOW DATABASES;
CREATE TABLE retail_transactions (
    TransactionID INT AUTO_INCREMENT PRIMARY KEY,
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description TEXT,
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(12,4),
    CustomerID INT,
    Country VARCHAR(100),
    Revenue DECIMAL(16,4),
    Year INT,
    Month INT,
    Day INT,
    DayOfWeek VARCHAR(15),
    YearMonth VARCHAR(7)
);
SHOW TABLES;
DESCRIBE retail_transactions;