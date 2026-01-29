CREATE DATABASE revenue_analysis;
USE revenue_analysis;
SELECT COUNT(*) FROM sales;
SELECT * FROM sales LIMIT 5;
SELECT
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(total_leakage), 2) AS total_leakage,
    ROUND(SUM(total_leakage) / SUM(Sales) * 100, 2) AS leakage_pct
FROM sales;
SELECT
    Region,
    ROUND(SUM(total_leakage), 2) AS leakage,
    ROUND(SUM(total_leakage) / SUM(Sales) * 100, 2) AS leakage_pct
FROM sales
GROUP BY Region;
SELECT
    `Product Name`,
    ROUND(SUM(total_leakage), 2) AS leakage
FROM sales
GROUP BY `Product Name`
ORDER BY leakage DESC
LIMIT 10;
SELECT
    CASE
        WHEN delivery_days <= 2 THEN 'Fast'
        WHEN delivery_days <= 5 THEN 'Medium'
        ELSE 'Slow'
    END AS delivery_speed,
    ROUND(SUM(total_leakage), 2) AS leakage
FROM sales
GROUP BY delivery_speed;


