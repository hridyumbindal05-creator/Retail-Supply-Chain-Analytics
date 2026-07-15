WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', o.order_date) AS month,
        SUM(oi.total_price) AS revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY DATE_TRUNC('month', o.order_date)
)

SELECT *
FROM monthly_sales
ORDER BY month;
WITH customer_sales AS (
    SELECT
        c.customer_name,
        SUM(oi.total_price) AS total_spent
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY c.customer_name
)

SELECT *
FROM customer_sales
ORDER BY total_spent DESC
LIMIT 10;
WITH product_sales AS (
    SELECT
        c.category_name,
        p.product_name,
        SUM(oi.total_price) AS revenue
    FROM categories c
    JOIN products p
        ON c.category_id = p.category_id
    JOIN order_items oi
        ON p.product_id = oi.product_id
    GROUP BY
        c.category_name,
        p.product_name
)

SELECT *
FROM product_sales
ORDER BY revenue DESC
LIMIT 20;
WITH warehouse_sales AS (
    SELECT
        w.warehouse_name,
        SUM(oi.total_price) AS revenue
    FROM warehouses w
    JOIN orders o
        ON w.warehouse_id = o.warehouse_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY w.warehouse_name
)

SELECT *
FROM warehouse_sales
ORDER BY revenue DESC;
