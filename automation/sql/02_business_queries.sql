SELECT
    ROUND(SUM(total_price), 2) AS total_revenue
FROM order_items;
SELECT
    p.product_name,
    SUM(oi.quantity) AS units_sold,
    ROUND(SUM(oi.total_price), 2) AS revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC
LIMIT 10;
SELECT
    c.customer_name,
    COUNT(o.order_id) AS total_orders,
    ROUND(SUM(oi.total_price), 2) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.customer_name
ORDER BY total_spent DESC
LIMIT 20;
SELECT
    r.region_name,
    ROUND(SUM(oi.total_price), 2) AS revenue
FROM regions r
JOIN orders o
    ON r.region_id = o.region_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY r.region_name
ORDER BY revenue DESC;
SELECT
    DATE_TRUNC('month', o.order_date) AS month,
    ROUND(SUM(oi.total_price), 2) AS revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;
SELECT
    c.category_name,
    ROUND(SUM(oi.total_price), 2) AS revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN categories c
    ON p.category_id = c.category_id
GROUP BY c.category_name
ORDER BY revenue DESC;
SELECT
    supplier_name,
    rating
FROM suppliers
ORDER BY rating DESC
LIMIT 10;