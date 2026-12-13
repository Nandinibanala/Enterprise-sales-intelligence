USE sales_intelligence;

-- 1. Sales by Region
SELECT Region, ROUND(SUM(Sales),2) AS Sales,
ROUND(SUM(Profit),2) AS Profit
FROM superstore GROUP BY Region ORDER BY Sales DESC;

-- 2. Sales by Category
SELECT Category, ROUND(SUM(Sales),2) AS Sales,
ROUND(SUM(Profit),2) AS Profit
FROM superstore GROUP BY Category ORDER BY Sales DESC;

-- 3. Top 10 Customers
SELECT `Customer Name`, ROUND(SUM(Sales),2) AS Sales
FROM superstore GROUP BY `Customer Name`
ORDER BY Sales DESC LIMIT 10;

-- 4. Top 10 Products
SELECT `Product Name`, ROUND(SUM(Sales),2) AS Sales
FROM superstore GROUP BY `Product Name`
ORDER BY Sales DESC LIMIT 10;

-- 5. Loss-making Products
SELECT `Product Name`, ROUND(SUM(Profit),2) AS Profit
FROM superstore GROUP BY `Product Name`
HAVING Profit < 0 ORDER BY Profit LIMIT 10;
-- 6. Monthly Revenue Ranking
SELECT
    DATE_FORMAT(`Order Date`, '%Y-%m') AS Month,
    ROUND(SUM(Sales), 2) AS Revenue,
    RANK() OVER (ORDER BY SUM(Sales) DESC) AS Revenue_Rank
FROM superstore
GROUP BY Month
ORDER BY Revenue_Rank;

-- 7. Running Total Revenue
SELECT
    DATE_FORMAT(`Order Date`, '%Y-%m') AS Month,
    ROUND(SUM(Sales), 2) AS Monthly_Revenue,
    ROUND(
        SUM(SUM(Sales)) OVER (
            ORDER BY DATE_FORMAT(`Order Date`, '%Y-%m')
        ), 2
    ) AS Running_Revenue
FROM superstore
GROUP BY Month
ORDER BY Month;

-- 8. Customer Sales Ranking
SELECT
    `Customer Name`,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    DENSE_RANK() OVER (ORDER BY SUM(Sales) DESC) AS Customer_Rank
FROM superstore
GROUP BY `Customer Name`
ORDER BY Customer_Rank
LIMIT 20;