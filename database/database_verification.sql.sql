SELECT COUNT(*) AS Total_Transactions
FROM business_intelligence.retail_transactions;
SELECT
    ROUND(SUM(Revenue), 2) AS Revenue_GBP,
    ROUND(SUM(Revenue) * 110, 2) AS Revenue_INR,
    ROUND(SUM(Revenue) * 110 / 10000000, 2) AS Revenue_Crore
FROM business_intelligence.retail_transactions;
SELECT *
FROM business_intelligence.retail_transactions
LIMIT 10;