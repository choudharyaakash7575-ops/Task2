-- Top Products
SELECT product_name, SUM(revenue) AS total_revenue
FROM sales_data
GROUP BY product_name
ORDER BY total_revenue DESC;

-- Best Category
SELECT category, SUM(revenue) AS total
FROM sales_data
GROUP BY category
ORDER BY total DESC;

-- Monthly Sales
SELECT MONTH(order_date) AS month, SUM(revenue)
FROM sales_data
GROUP BY month
ORDER BY month;

-- Top Customers
SELECT customer_name, SUM(revenue) AS total
FROM sales_data
GROUP BY customer_name
ORDER BY total DESC;