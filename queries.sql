USE sales_db

-- 1.TOTAL ROWS
SELECT * FROM sales;
SELECT COUNT(*) FROM sales;

-- CATEGORY THAT EARNS MOST
SELECT * FROM sales;
SELECT category, ROUND(SUM(sales), 2) AS total_sales,
	   ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY category
ORDER BY total_sales DESC;

-- REGION PERFORMS BEST
SELECT * FROM sales;
SELECT region, ROUND(SUM(sales), 2) AS total_sales,
       ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

-- SUB-CATEGORIES MAKING A LOSS
SELECT * FROM sales;
SELECT sub_category, ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY sub_category
HAVING total_profIt < 0
ORDER BY sub_category;

-- TOP 10 CUSTOMERS
SELECT * FROM sales;
SELECT customer_name, ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;