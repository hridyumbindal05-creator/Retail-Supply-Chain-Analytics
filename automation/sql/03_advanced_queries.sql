SELECT
e.employee_name,
COUNT(DISTINCT o.order_id) AS total_orders,
ROUND(SUM(oi.total_price),2) AS revenue
FROM employees e
JOIN orders o
ON e.employee_id=o.employee_id
JOIN order_items oi
ON o.order_id=oi.order_id
GROUP BY e.employee_name
ORDER BY revenue DESC
LIMIT 10;
SELECT
w.warehouse_name,
COUNT(DISTINCT o.order_id) AS orders_processed,
ROUND(SUM(oi.total_price),2) revenue
FROM warehouses w
JOIN orders o
ON w.warehouse_id=o.warehouse_id
JOIN order_items oi
ON o.order_id=oi.order_id
GROUP BY w.warehouse_name
ORDER BY revenue DESC;
SELECT
ROUND(AVG(order_total),2) AS average_order_value
FROM
(
SELECT
order_id,
SUM(total_price) order_total
FROM order_items
GROUP BY order_id
)x;
SELECT
p.product_name,
COUNT(r.return_id) total_returns
FROM returns r
JOIN products p
ON r.product_id=p.product_id
GROUP BY p.product_name
ORDER BY total_returns DESC
LIMIT 10;
SELECT
s.supplier_name,
ROUND(SUM(oi.total_price),2) revenue
FROM suppliers s
JOIN products p
ON s.supplier_id=p.supplier_id
JOIN order_items oi
ON p.product_id=oi.product_id
GROUP BY s.supplier_name
ORDER BY revenue DESC
LIMIT 15;
SELECT
c.customer_name,
COUNT(DISTINCT o.order_id) total_orders,
ROUND(SUM(oi.total_price),2) lifetime_value
FROM customers c
JOIN orders o
ON c.customer_id=o.customer_id
JOIN order_items oi
ON o.order_id=oi.order_id
GROUP BY c.customer_name
ORDER BY lifetime_value DESC
LIMIT 20;
SELECT
DATE_TRUNC('month',o.order_date) month,
ROUND(SUM(oi.total_price),2) revenue
FROM orders o
JOIN order_items oi
ON o.order_id=oi.order_id
GROUP BY month
ORDER BY month;