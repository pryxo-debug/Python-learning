-- Global Superstore analytics starter queries
-- IMPORTANT: Replace table/column names after inspecting your actual dataset.
-- Assumed table: orders
-- Assumed columns: order_id, order_date, ship_date, ship_mode, customer_id,
-- customer_name, segment, country, city, state, region, product_id,
-- category, sub_category, product_name, sales, quantity, discount, profit.

-- 1. Dataset coverage and row count
SELECT COUNT(*) AS row_count,
       MIN(order_date) AS first_order,
       MAX(order_date) AS last_order
FROM orders;

-- 2. Missing-value profile for key analytical fields
SELECT
  SUM(CASE WHEN order_id IS NULL THEN 1 ELSE 0 END) AS missing_order_id,
  SUM(CASE WHEN order_date IS NULL THEN 1 ELSE 0 END) AS missing_order_date,
  SUM(CASE WHEN sales IS NULL THEN 1 ELSE 0 END) AS missing_sales,
  SUM(CASE WHEN profit IS NULL THEN 1 ELSE 0 END) AS missing_profit
FROM orders;

-- 3. Sales and profit by region
SELECT region, SUM(sales) AS total_sales, SUM(profit) AS total_profit
FROM orders
GROUP BY region
ORDER BY total_sales DESC;

-- 4. Category / sub-category performance
SELECT category, sub_category,
       SUM(sales) AS total_sales,
       SUM(profit) AS total_profit,
       SUM(quantity) AS units_sold
FROM orders
GROUP BY category, sub_category
ORDER BY total_sales DESC;

-- 5. Monthly sales trend (syntax may vary by database)
SELECT EXTRACT(YEAR FROM order_date) AS order_year,
       EXTRACT(MONTH FROM order_date) AS order_month,
       SUM(sales) AS monthly_sales,
       SUM(profit) AS monthly_profit
FROM orders
GROUP BY EXTRACT(YEAR FROM order_date), EXTRACT(MONTH FROM order_date)
ORDER BY order_year, order_month;

-- 6. Discount and profitability check
SELECT discount,
       COUNT(*) AS order_lines,
       AVG(profit) AS average_profit,
       SUM(sales) AS sales
FROM orders
GROUP BY discount
ORDER BY discount;

-- 7. Top customers by sales
SELECT customer_id, customer_name,
       SUM(sales) AS total_sales,
       SUM(profit) AS total_profit
FROM orders
GROUP BY customer_id, customer_name
ORDER BY total_sales DESC
FETCH FIRST 10 ROWS ONLY;
