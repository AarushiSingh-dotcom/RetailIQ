USE business_intelligence;
SELECT COUNT(*) FROM retail_transactions;
SELECT ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_transactions;
SELECT COUNT(DISTINCT InvoiceNo) AS Total_Orders
FROM retail_transactions;
SELECT COUNT(DISTINCT CustomerID) AS Total_Customers
FROM retail_transactions;
SELECT SUM(Quantity) AS Total_Products_Sold
FROM retail_transactions;
SELECT ROUND(
    SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2
) AS Average_Order_Value
FROM retail_transactions;
SELECT 
    YearMonth,
    ROUND(SUM(Revenue), 2) AS Monthly_Revenue
FROM retail_transactions
GROUP BY YearMonth
ORDER BY YearMonth;
SELECT 
    StockCode,
    MAX(Description) AS Product,
    ROUND(SUM(Revenue), 2) AS Product_Revenue
FROM retail_transactions
GROUP BY StockCode
ORDER BY Product_Revenue DESC
LIMIT 10;
SELECT 
    StockCode,
    MAX(Description) AS Product,
    SUM(Quantity) AS Units_Sold
FROM retail_transactions
GROUP BY StockCode
ORDER BY Units_Sold DESC
LIMIT 10;
SELECT 
    Country,
    ROUND(SUM(Revenue), 2) AS Country_Revenue
FROM retail_transactions
GROUP BY Country
ORDER BY Country_Revenue DESC
LIMIT 10;
SELECT 
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Spent
FROM retail_transactions
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Spent DESC
LIMIT 10;
SELECT 
    DayOfWeek,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM retail_transactions
GROUP BY DayOfWeek
ORDER BY Total_Revenue DESC;
