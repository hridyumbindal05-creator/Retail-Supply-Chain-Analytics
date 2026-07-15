CREATE INDEX idx_orders_order_date
ON orders(order_date);
CREATE INDEX idx_orders_customer
ON orders(customer_id);
CREATE INDEX idx_products_category
ON products(category_id);
CREATE INDEX idx_customers_region
ON customers(region_id);
CREATE INDEX idx_inventory_product
ON inventory(product_id);