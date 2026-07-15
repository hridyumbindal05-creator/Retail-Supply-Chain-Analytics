SELECT *
FROM customers
LIMIT 10;
SELECT *
FROM products
LIMIT 10;
SELECT *
FROM orders
ORDER BY order_date DESC
LIMIT 20;
SELECT
order_status,
COUNT(*) AS total_orders
FROM orders
GROUP BY order_status;
SELECT
payment_method,
COUNT(*) AS payments
FROM payments
GROUP BY payment_method;
SELECT
category_name
FROM categories
ORDER BY category_name;
SELECT
warehouse_name,
city
FROM warehouses;
SELECT
employee_name,
salary
FROM employees
ORDER BY salary DESC
LIMIT 20;
SELECT
customer_name,
join_date
FROM customers
ORDER BY join_date DESC
LIMIT 20;
SELECT
supplier_name,
rating
FROM suppliers
ORDER BY rating DESC;
