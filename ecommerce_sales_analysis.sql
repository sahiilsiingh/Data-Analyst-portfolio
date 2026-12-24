CREATE DATABASE IF NOT EXISTS ecommerce_sql_project;
USE ecommerce_sql_project;

SELECT COUNT(*) AS total_orders FROM orders;
SELECT COUNT(*) AS total_details FROM details;


SELECT 
    COUNT(DISTINCT `Order ID`) AS total_orders,
    SUM(Amount) AS total_revenue,
    SUM(Profit) AS total_profit,
    SUM(Quantity) AS total_quantity,
    ROUND(SUM(Profit) / SUM(Amount) * 100, 2) AS profit_margin_pct
FROM details;


SELECT 
    o.State,
    COUNT(DISTINCT o.`Order ID`) AS total_orders,
    SUM(d.Amount) AS total_revenue,
    SUM(d.Profit) AS total_profit
FROM orders o
INNER JOIN details d 
    ON o.`Order ID` = d.`Order ID`
GROUP BY o.State
ORDER BY total_revenue DESC
LIMIT 5;


SELECT 
    Category,
    `Sub-Category`,
    SUM(Amount) AS total_revenue,
    SUM(Profit) AS total_profit
FROM details
GROUP BY Category, `Sub-Category`
HAVING total_profit < 0
ORDER BY total_profit ASC;


SELECT 
    o.CustomerName,
    o.State,
    SUM(d.Amount) AS total_spent,
    SUM(d.Profit) AS total_profit
FROM orders o
JOIN details d 
    ON o.`Order ID` = d.`Order ID`
GROUP BY o.CustomerName, o.State
ORDER BY total_spent DESC
LIMIT 5;


SELECT 
    PaymentMode,
    SUM(Quantity) AS total_quantity,
    SUM(Amount) AS total_revenue,
    ROUND(SUM(Amount) * 100.0 / (SELECT SUM(Amount) FROM details), 2) AS revenue_share_pct
FROM details
GROUP BY PaymentMode
ORDER BY total_revenue DESC;


SELECT 
    DATE_FORMAT(STR_TO_DATE(o.`Order Date`, '%d-%m-%Y'), '%Y-%m') AS order_month,
    SUM(d.Amount) AS monthly_revenue,
    SUM(d.Profit) AS monthly_profit
FROM orders o
JOIN details d 
    ON o.`Order ID` = d.`Order ID`
GROUP BY order_month
ORDER BY order_month;


WITH state_category_sales AS (
    SELECT 
        o.State,
        d.Category,
        SUM(d.Amount) AS total_revenue,
        RANK() OVER (PARTITION BY o.State ORDER BY SUM(d.Amount) DESC) AS rnk
    FROM orders o
    JOIN details d 
        ON o.`Order ID` = d.`Order ID`
    GROUP BY o.State, d.Category
)
SELECT State, Category, total_revenue
FROM state_category_sales
WHERE rnk = 1
ORDER BY total_revenue DESC;
