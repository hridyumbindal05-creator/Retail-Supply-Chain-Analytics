SELECT
    p.product_name,
    ROUND(SUM(oi.total_price),2) revenue,
    RANK() OVER(
        ORDER BY SUM(oi.total_price) DESC
    ) product_rank
FROM products p
JOIN order_items oi
ON p.product_id=oi.product_id
GROUP BY p.product_name;
SELECT
    c.customer_name,
    ROUND(SUM(oi.total_price),2) spending,

    DENSE_RANK() OVER(
        ORDER BY SUM(oi.total_price) DESC
    ) spending_rank

FROM customers c
JOIN orders o
ON c.customer_id=o.customer_id
JOIN order_items oi
ON o.order_id=oi.order_id
GROUP BY c.customer_name;
SELECT
    employee_name,
    salary,

    ROW_NUMBER() OVER(
        ORDER BY salary DESC
    ) employee_number

FROM employees;
WITH monthly_sales AS
(
SELECT

DATE_TRUNC('month',o.order_date) month,
SUM(oi.total_price) revenue

FROM orders o
JOIN order_items oi
ON o.order_id=oi.order_id

GROUP BY month
)

SELECT

month,
revenue,

SUM(revenue)
OVER(
ORDER BY month
) running_revenue

FROM monthly_sales;
WITH monthly_sales AS
(
SELECT

DATE_TRUNC('month',o.order_date) month,
SUM(oi.total_price) revenue

FROM orders o
JOIN order_items oi
ON o.order_id=oi.order_id

GROUP BY month
)

SELECT

month,
revenue,

LAG(revenue)
OVER(
ORDER BY month
) previous_month

FROM monthly_sales;
WITH monthly_sales AS
(
SELECT

DATE_TRUNC('month',o.order_date) month,
SUM(oi.total_price) revenue

FROM orders o
JOIN order_items oi
ON o.order_id=oi.order_id

GROUP BY month
)

SELECT

month,
revenue,

LEAD(revenue)
OVER(
ORDER BY month
) next_month

FROM monthly_sales;