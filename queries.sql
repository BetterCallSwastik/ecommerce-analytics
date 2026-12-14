-- 1. Executive KPIs
SELECT ROUND(SUM(revenue),2) AS revenue, COUNT(DISTINCT order_id) AS orders, COUNT(DISTINCT customer_id) AS active_customers, ROUND(SUM(revenue)/NULLIF(COUNT(DISTINCT order_id),0),2) AS avg_order_value FROM sales;
-- 2. Monthly growth using CTE and LAG
WITH monthly AS (SELECT substr(order_date,1,7) AS month,SUM(revenue) AS revenue FROM sales GROUP BY 1), previous AS (SELECT *,LAG(revenue) OVER(ORDER BY month) AS prior FROM monthly) SELECT month,ROUND(revenue,2) AS revenue,ROUND(100.0*(revenue-prior)/NULLIF(prior,0),2) AS growth_pct FROM previous ORDER BY month;
-- 3. Category performance
SELECT category, SUM(quantity) AS units,ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC;
-- 4. Top customers using ranking
WITH totals AS (SELECT c.customer_id,c.name,SUM(s.revenue) AS spend FROM customers c JOIN sales s USING(customer_id) GROUP BY c.customer_id,c.name) SELECT *,DENSE_RANK() OVER(ORDER BY spend DESC) AS spend_rank FROM totals ORDER BY spend_rank LIMIT 10;
-- 5. Customer segmentation including inactive customers
WITH totals AS (SELECT c.customer_id,c.name,COALESCE(SUM(s.revenue),0) AS spend FROM customers c LEFT JOIN sales s USING(customer_id) GROUP BY c.customer_id,c.name) SELECT *,CASE WHEN spend=0 THEN 'Inactive' WHEN spend>=20000 THEN 'High value' WHEN spend>=5000 THEN 'Regular' ELSE 'Low spend' END AS segment FROM totals ORDER BY spend DESC;
-- 6. Products above average product revenue (subquery)
WITH totals AS (SELECT product,SUM(revenue) AS revenue FROM sales GROUP BY product_id,product) SELECT * FROM totals WHERE revenue>(SELECT AVG(revenue) FROM totals) ORDER BY revenue DESC;
-- 7. Low stock inventory
SELECT name,category,stock FROM products WHERE stock<15 ORDER BY stock;
-- 8. Order status distribution
SELECT status,COUNT(*) AS orders,ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM orders),2) AS pct FROM orders GROUP BY status;
-- 9. City revenue
SELECT c.city,ROUND(SUM(s.revenue),2) AS revenue FROM sales s JOIN customers c USING(customer_id) GROUP BY c.city ORDER BY revenue DESC;
-- 10. Repeat purchase rate
WITH counts AS (SELECT customer_id,COUNT(DISTINCT order_id) AS purchases FROM sales GROUP BY customer_id) SELECT COUNT(*) AS buyers, SUM(CASE WHEN purchases>1 THEN 1 ELSE 0 END) AS repeat_buyers,ROUND(100.0*AVG(CASE WHEN purchases>1 THEN 1.0 ELSE 0 END),2) AS repeat_pct FROM counts;
-- 11. Running monthly revenue
WITH monthly AS (SELECT substr(order_date,1,7) AS month,SUM(revenue) AS revenue FROM sales GROUP BY 1) SELECT month,revenue,SUM(revenue) OVER(ORDER BY month ROWS UNBOUNDED PRECEDING) AS cumulative_revenue FROM monthly ORDER BY month;
-- 12. Customers without completed purchases (NOT EXISTS)
SELECT c.customer_id,c.name FROM customers c WHERE NOT EXISTS (SELECT 1 FROM sales s WHERE s.customer_id=c.customer_id);
