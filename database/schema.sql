-- ==========================================
-- Retail Supply Chain Analytics Database
-- PART 1
-- ==========================================

DROP SCHEMA public CASCADE;
CREATE SCHEMA public;

-- ==========================================
-- REGIONS
-- ==========================================

CREATE TABLE regions (
    region_id INT PRIMARY KEY,
    region_name VARCHAR(50) NOT NULL UNIQUE,
    country VARCHAR(50) NOT NULL
);

-- ==========================================
-- CATEGORIES
-- ==========================================

CREATE TABLE categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT
);

-- ==========================================
-- SUPPLIERS
-- ==========================================

CREATE TABLE suppliers (
    supplier_id INT PRIMARY KEY,
    supplier_name VARCHAR(200) NOT NULL,
    contact_person VARCHAR(150),
    email VARCHAR(150),
    phone VARCHAR(30),
    city VARCHAR(100),
    region_id INT NOT NULL,
    rating DECIMAL(2,1),
    created_at DATE,

    CONSTRAINT fk_supplier_region
        FOREIGN KEY(region_id)
        REFERENCES regions(region_id)
);

-- ==========================================
-- WAREHOUSES
-- ==========================================

CREATE TABLE warehouses (
    warehouse_id INT PRIMARY KEY,
    warehouse_name VARCHAR(200) NOT NULL,
    city VARCHAR(100),
    region_id INT NOT NULL,
    capacity_sqft INT,
    manager_name VARCHAR(150),
    opened_date DATE,

    CONSTRAINT fk_warehouse_region
        FOREIGN KEY(region_id)
        REFERENCES regions(region_id)
);
-- ==========================================
-- EMPLOYEES
-- ==========================================

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(150) NOT NULL,
    email VARCHAR(150),
    phone VARCHAR(30),
    role VARCHAR(100),
    warehouse_id INT NOT NULL,
    region_id INT NOT NULL,
    hire_date DATE,
    salary INT,
    is_active BOOLEAN,

    CONSTRAINT fk_employee_warehouse
        FOREIGN KEY (warehouse_id)
        REFERENCES warehouses(warehouse_id),

    CONSTRAINT fk_employee_region
        FOREIGN KEY (region_id)
        REFERENCES regions(region_id)
);

-- ==========================================
-- CUSTOMERS
-- ==========================================

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(150) NOT NULL,
    email VARCHAR(150),
    phone VARCHAR(30),
    city VARCHAR(100),
    region_id INT NOT NULL,
    segment VARCHAR(50),
    join_date DATE,

    CONSTRAINT fk_customer_region
        FOREIGN KEY (region_id)
        REFERENCES regions(region_id)
);

-- ==========================================
-- PRODUCTS
-- ==========================================

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL,
    category_id INT NOT NULL,
    supplier_id INT NOT NULL,
    brand VARCHAR(100),
    unit VARCHAR(30),
    cost_price DECIMAL(10,2),
    selling_price DECIMAL(10,2),
    is_active BOOLEAN,

    CONSTRAINT fk_product_category
        FOREIGN KEY (category_id)
        REFERENCES categories(category_id),

    CONSTRAINT fk_product_supplier
        FOREIGN KEY (supplier_id)
        REFERENCES suppliers(supplier_id)
);

-- ==========================================
-- INVENTORY
-- ==========================================

CREATE TABLE inventory (
    inventory_id INT PRIMARY KEY,
    warehouse_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity_available INT,
    reorder_level INT,
    last_restock_date DATE,

    CONSTRAINT fk_inventory_warehouse
        FOREIGN KEY (warehouse_id)
        REFERENCES warehouses(warehouse_id),

    CONSTRAINT fk_inventory_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id)
);
-- ==========================================
-- PURCHASE ORDERS
-- ==========================================

CREATE TABLE purchase_orders (
    po_id INT PRIMARY KEY,
    supplier_id INT NOT NULL,
    warehouse_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_cost DECIMAL(10,2),
    total_cost DECIMAL(12,2),
    order_date DATE,
    expected_delivery_date DATE,
    status VARCHAR(50),

    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- ==========================================
-- ORDERS
-- ==========================================

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    employee_id INT NOT NULL,
    warehouse_id INT NOT NULL,
    region_id INT NOT NULL,
    order_date DATE,
    order_status VARCHAR(50),
    payment_method VARCHAR(50),

    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id),
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
);

-- ==========================================
-- ORDER ITEMS
-- ==========================================

CREATE TABLE order_items (
    order_item_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT,
    unit_price DECIMAL(10,2),
    discount_pct DECIMAL(5,2),
    total_price DECIMAL(12,2),

    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- ==========================================
-- PAYMENTS
-- ==========================================

CREATE TABLE payments (
    payment_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    payment_date DATE,
    amount DECIMAL(12,2),
    payment_method VARCHAR(50),
    payment_status VARCHAR(50),

    FOREIGN KEY (order_id) REFERENCES orders(order_id)
);
-- ==========================================
-- SHIPMENTS
-- ==========================================

CREATE TABLE shipments (
    shipment_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    warehouse_id INT NOT NULL,
    shipment_date DATE,
    expected_delivery_date DATE,
    actual_delivery_date DATE,
    carrier VARCHAR(100),
    delivery_status VARCHAR(50),
    is_delayed BOOLEAN,

    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id)
);

-- ==========================================
-- RETURNS
-- ==========================================

CREATE TABLE returns (
    return_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    order_item_id INT NOT NULL,
    product_id INT NOT NULL,
    return_date DATE,
    reason TEXT,
    refund_amount DECIMAL(12,2),
    return_status VARCHAR(50),

    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (order_item_id) REFERENCES order_items(order_item_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- ==========================================
-- PROMOTIONS
-- ==========================================

CREATE TABLE promotions (
    promotion_id INT PRIMARY KEY,
    promotion_name VARCHAR(150),
    category_id INT NOT NULL,
    discount_percent DECIMAL(5,2),
    start_date DATE,
    end_date DATE,

    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

-- ==========================================
-- SALES TARGETS
-- ==========================================

CREATE TABLE sales_targets (
    target_id INT PRIMARY KEY,
    employee_id INT NOT NULL,
    region_id INT NOT NULL,
    month INT,
    year INT,
    target_amount DECIMAL(12,2),
    achieved_amount DECIMAL(12,2),

    FOREIGN KEY (employee_id) REFERENCES employees(employee_id),
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
);