"""
generate_data.py
=================
Retail Supply Chain Analytics System - Synthetic Data Generator

Generates realistic, referentially-consistent CSV datasets for a retail
supply chain analytics platform (Indian market context) and writes them
to data/raw/.

Author: Senior Data Engineer / PostgreSQL Developer
"""

import os
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
from faker import Faker

# --------------------------------------------------------------------------
# SETUP
# --------------------------------------------------------------------------

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

fake = Faker("en_IN")
Faker.seed(SEED)

OUTPUT_DIR = os.path.join("data", "raw")
os.makedirs(OUTPUT_DIR, exist_ok=True)

TODAY = datetime(2025, 12, 31)
DATA_START = datetime(2022, 1, 1)


def save_csv(df: pd.DataFrame, name: str) -> None:
    path = os.path.join(OUTPUT_DIR, f"{name}.csv")
    df.to_csv(path, index=False)
    print(f"[OK] {name:<20} -> {len(df):>8,} rows  ({path})")


def random_date(start: datetime, end: datetime) -> datetime:
    delta = (end - start).days
    if delta <= 0:
        return start
    return start + timedelta(days=random.randint(0, delta), seconds=random.randint(0, 86399))


def random_dates_array(start: datetime, end: datetime, n: int) -> np.ndarray:
    """Vectorized random date generation between start and end (returns pandas Timestamps)."""
    delta_days = (end - start).days
    offsets = np.random.randint(0, max(delta_days, 1), size=n)
    seconds = np.random.randint(0, 86400, size=n)
    return np.array(
        [start + timedelta(days=int(d), seconds=int(s)) for d, s in zip(offsets, seconds)]
    )


# --------------------------------------------------------------------------
# REFERENCE DATA (Indian market context)
# --------------------------------------------------------------------------

INDIAN_REGIONS = ["North", "South", "East", "West", "Central"]

INDIAN_CITIES_BY_REGION = {
    "North": ["Delhi", "Chandigarh", "Lucknow", "Jaipur", "Amritsar", "Dehradun"],
    "South": ["Bengaluru", "Chennai", "Hyderabad", "Kochi", "Coimbatore", "Mysuru"],
    "East": ["Kolkata", "Bhubaneswar", "Patna", "Guwahati", "Ranchi", "Siliguri"],
    "West": ["Mumbai", "Pune", "Ahmedabad", "Surat", "Nagpur", "Rajkot"],
    "Central": ["Bhopal", "Indore", "Raipur", "Gwalior", "Jabalpur", "Ujjain"],
}

CATEGORY_DATA = [
    ("Electronics", "Consumer electronics, gadgets and accessories"),
    ("Groceries", "Daily essentials, packaged food and beverages"),
    ("Apparel", "Men's, women's and kids clothing"),
    ("Home & Kitchen", "Furniture, kitchenware and home decor"),
    ("Personal Care", "Beauty, hygiene and wellness products"),
    ("Footwear", "Shoes, sandals and sports footwear"),
    ("Furniture", "Home and office furniture"),
    ("Sports & Fitness", "Sportswear, equipment and fitness gear"),
]

PRODUCT_TEMPLATES = {
    "Electronics": {
        "types": ["Smartphone", "LED Television", "Bluetooth Speaker", "Laptop",
                   "Wireless Earbuds", "Smartwatch", "Power Bank", "Home Theatre System"],
        "brands": ["Samsung", "LG", "Sony", "boAt", "Mi", "OnePlus", "Realme", "JBL"],
    },
    "Groceries": {
        "types": ["Basmati Rice 5kg", "Toor Dal 1kg", "Sunflower Oil 1L", "Atta 10kg",
                   "Green Tea Pack", "Masala Mix", "Sugar 1kg", "Salt 1kg"],
        "brands": ["Tata", "Fortune", "Aashirvaad", "Patanjali", "India Gate", "Saffola"],
    },
    "Apparel": {
        "types": ["Men's Cotton Shirt", "Women's Kurti", "Kids T-Shirt", "Denim Jeans",
                   "Formal Trousers", "Ethnic Saree", "Winter Jacket", "Casual Hoodie"],
        "brands": ["Fabindia", "Allen Solly", "Peter England", "Levi's", "Biba", "W"],
    },
    "Home & Kitchen": {
        "types": ["Non-Stick Cookware Set", "Pressure Cooker", "Dinner Set", "Bedsheet Set",
                   "Storage Containers", "Table Lamp", "Curtain Set", "Cushion Covers"],
        "brands": ["Prestige", "Hawkins", "Milton", "Cello", "Wonderchef", "Bombay Dyeing"],
    },
    "Personal Care": {
        "types": ["Face Wash", "Shampoo 400ml", "Body Lotion", "Hair Oil", "Deodorant",
                   "Sunscreen SPF50", "Toothpaste", "Talcum Powder"],
        "brands": ["Himalaya", "Nivea", "Dabur", "Lakme", "Patanjali", "Dove"],
    },
    "Footwear": {
        "types": ["Running Shoes", "Formal Leather Shoes", "Casual Sneakers", "Sandals",
                   "Flip Flops", "Sports Shoes", "Loafers", "Kids School Shoes"],
        "brands": ["Bata", "Woodland", "Puma", "Adidas", "Nike", "Liberty"],
    },
    "Furniture": {
        "types": ["Wooden Study Table", "Office Chair", "3-Seater Sofa", "Bookshelf",
                   "Bed Frame Queen Size", "Dining Table Set", "TV Unit", "Wardrobe"],
        "brands": ["Godrej Interio", "Urban Ladder", "Nilkamal", "Durian", "Pepperfry"],
    },
    "Sports & Fitness": {
        "types": ["Yoga Mat", "Cricket Bat", "Football", "Dumbbell Set", "Cycling Helmet",
                   "Badminton Racket", "Skipping Rope", "Gym Gloves"],
        "brands": ["Nivia", "Cosco", "SG", "Yonex", "Decathlon", "Boldfit"],
    },
}

WAREHOUSE_NAME_SUFFIX = ["Fulfilment Centre", "Distribution Hub", "Logistics Park", "Warehouse"]

EMPLOYEE_ROLES = ["Warehouse Manager", "Sales Executive", "Logistics Coordinator",
                   "Procurement Officer", "Customer Support", "Inventory Analyst",
                   "Regional Manager", "Delivery Supervisor"]

CUSTOMER_SEGMENTS = ["Retail", "Corporate", "Wholesale"]
CUSTOMER_SEGMENT_WEIGHTS = [0.70, 0.20, 0.10]

PAYMENT_METHODS = ["UPI", "Card", "Net Banking", "COD"]
PAYMENT_METHOD_WEIGHTS = [0.40, 0.25, 0.15, 0.20]

ORDER_STATUSES = ["Delivered", "Shipped", "Processing", "Cancelled", "Pending"]
ORDER_STATUS_WEIGHTS = [0.65, 0.12, 0.10, 0.08, 0.05]

RETURN_REASONS = ["Defective Product", "Wrong Item Delivered", "Size Issue",
                   "Better Price Found Elsewhere", "Not as Described", "Changed Mind",
                   "Late Delivery", "Damaged in Transit"]

PO_STATUSES = ["Received", "Pending", "Cancelled", "Partially Received"]
PO_STATUS_WEIGHTS = [0.70, 0.15, 0.05, 0.10]


# --------------------------------------------------------------------------
# 1. REGIONS
# --------------------------------------------------------------------------

def generate_regions() -> pd.DataFrame:
    rows = []
    for i, region_name in enumerate(INDIAN_REGIONS, start=1):
        rows.append({
            "region_id": i,
            "region_name": region_name,
            "country": "India",
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 2. CATEGORIES
# --------------------------------------------------------------------------

def generate_categories() -> pd.DataFrame:
    rows = []
    for i, (name, desc) in enumerate(CATEGORY_DATA, start=1):
        rows.append({
            "category_id": i,
            "category_name": name,
            "description": desc,
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 3. SUPPLIERS
# --------------------------------------------------------------------------

def generate_suppliers(n: int, regions_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    region_ids = regions_df["region_id"].tolist()
    for i in range(1, n + 1):
        region_id = random.choice(region_ids)
        region_name = regions_df.loc[regions_df["region_id"] == region_id, "region_name"].iloc[0]
        city = random.choice(INDIAN_CITIES_BY_REGION[region_name])
        rows.append({
            "supplier_id": i,
            "supplier_name": fake.company() + " " + random.choice(
                ["Pvt Ltd", "Traders", "Enterprises", "Industries", "Exports", "& Co."]),
            "contact_person": fake.name(),
            "email": fake.company_email(),
            "phone": fake.phone_number(),
            "city": city,
            "region_id": region_id,
            "rating": round(random.uniform(2.5, 5.0), 1),
            "created_at": random_date(DATA_START, TODAY).date(),
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 4. WAREHOUSES
# --------------------------------------------------------------------------

def generate_warehouses(n: int, regions_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    region_ids = regions_df["region_id"].tolist()
    used_cities = set()
    for i in range(1, n + 1):
        region_id = region_ids[(i - 1) % len(region_ids)]
        region_name = regions_df.loc[regions_df["region_id"] == region_id, "region_name"].iloc[0]
        city = random.choice(INDIAN_CITIES_BY_REGION[region_name])
        rows.append({
            "warehouse_id": i,
            "warehouse_name": f"{city} {random.choice(WAREHOUSE_NAME_SUFFIX)}",
            "city": city,
            "region_id": region_id,
            "capacity_sqft": random.randint(10000, 100000),
            "manager_name": fake.name(),
            "opened_date": random_date(DATA_START, TODAY - timedelta(days=180)).date(),
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 5. EMPLOYEES
# --------------------------------------------------------------------------

def generate_employees(n: int, warehouses_df: pd.DataFrame, regions_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    warehouse_ids = warehouses_df["warehouse_id"].tolist()
    wh_region_map = dict(zip(warehouses_df["warehouse_id"], warehouses_df["region_id"]))
    for i in range(1, n + 1):
        warehouse_id = random.choice(warehouse_ids)
        region_id = wh_region_map[warehouse_id]
        role = random.choice(EMPLOYEE_ROLES)
        hire_date = random_date(DATA_START, TODAY - timedelta(days=30))
        rows.append({
            "employee_id": i,
            "employee_name": fake.name(),
            "email": fake.free_email(),
            "phone": fake.phone_number(),
            "role": role,
            "warehouse_id": warehouse_id,
            "region_id": region_id,
            "hire_date": hire_date.date(),
            "salary": random.randint(22000, 120000),
            "is_active": np.random.choice([True, False], p=[0.92, 0.08]),
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 6. CUSTOMERS
# --------------------------------------------------------------------------

def generate_customers(n: int, regions_df: pd.DataFrame) -> pd.DataFrame:
    region_ids = regions_df["region_id"].tolist()
    region_names = regions_df["region_name"].tolist()
    region_id_arr = np.random.choice(region_ids, size=n)
    segment_arr = np.random.choice(CUSTOMER_SEGMENTS, size=n, p=CUSTOMER_SEGMENT_WEIGHTS)
    join_dates = random_dates_array(DATA_START, TODAY, n)

    rows = []
    for i in range(n):
        region_id = int(region_id_arr[i])
        region_name = regions_df.loc[regions_df["region_id"] == region_id, "region_name"].iloc[0]
        city = random.choice(INDIAN_CITIES_BY_REGION[region_name])
        rows.append({
            "customer_id": i + 1,
            "customer_name": fake.name(),
            "email": fake.free_email(),
            "phone": fake.phone_number(),
            "city": city,
            "region_id": region_id,
            "segment": segment_arr[i],
            "join_date": pd.Timestamp(join_dates[i]).date(),
        })
        if (i + 1) % 10000 == 0:
            print(f"  ... generated {i + 1:,} customers")
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 7. PRODUCTS
# --------------------------------------------------------------------------

def generate_products(n: int, categories_df: pd.DataFrame, suppliers_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    supplier_ids = suppliers_df["supplier_id"].tolist()
    categories = categories_df.to_dict("records")
    products_per_category = n // len(categories)
    remainder = n % len(categories)

    product_id = 1
    for idx, cat in enumerate(categories):
        cat_name = cat["category_name"]
        cat_id = cat["category_id"]
        template = PRODUCT_TEMPLATES[cat_name]
        count = products_per_category + (1 if idx < remainder else 0)
        for _ in range(count):
            p_type = random.choice(template["types"])
            brand = random.choice(template["brands"])
            model_no = random.randint(100, 999)
            selling_price = round(random.uniform(150, 45000), 2)
            cost_price = round(selling_price * random.uniform(0.55, 0.85), 2)
            rows.append({
                "product_id": product_id,
                "product_name": f"{brand} {p_type} {model_no}",
                "category_id": cat_id,
                "supplier_id": random.choice(supplier_ids),
                "brand": brand,
                "unit": random.choice(["piece", "pack", "box", "kg", "set"]),
                "cost_price": cost_price,
                "selling_price": selling_price,
                "is_active": np.random.choice([True, False], p=[0.95, 0.05]),
            })
            product_id += 1
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 8. INVENTORY
# --------------------------------------------------------------------------

def generate_inventory(warehouses_df: pd.DataFrame, products_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    inventory_id = 1
    warehouse_ids = warehouses_df["warehouse_id"].tolist()
    product_ids = products_df["product_id"].tolist()

    for warehouse_id in warehouse_ids:
        # each warehouse stocks a random 60-90% subset of the catalog
        sample_size = int(len(product_ids) * random.uniform(0.6, 0.9))
        stocked_products = random.sample(product_ids, sample_size)
        for product_id in stocked_products:
            reorder_level = random.randint(10, 50)
            rows.append({
                "inventory_id": inventory_id,
                "warehouse_id": warehouse_id,
                "product_id": product_id,
                "quantity_available": random.randint(0, 2000),
                "reorder_level": reorder_level,
                "last_restock_date": random_date(TODAY - timedelta(days=180), TODAY).date(),
            })
            inventory_id += 1
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 9. PURCHASE ORDERS
# --------------------------------------------------------------------------

def generate_purchase_orders(n: int, suppliers_df: pd.DataFrame, warehouses_df: pd.DataFrame,
                               products_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    product_supplier_map = dict(zip(products_df["product_id"], products_df["supplier_id"]))
    product_cost_map = dict(zip(products_df["product_id"], products_df["cost_price"]))
    product_ids = products_df["product_id"].tolist()
    warehouse_ids = warehouses_df["warehouse_id"].tolist()

    for i in range(1, n + 1):
        product_id = random.choice(product_ids)
        supplier_id = product_supplier_map[product_id]
        unit_cost = product_cost_map[product_id]
        quantity = random.randint(50, 1000)
        order_date = random_date(DATA_START, TODAY - timedelta(days=5))
        expected_delivery = order_date + timedelta(days=random.randint(3, 21))
        status = np.random.choice(PO_STATUSES, p=PO_STATUS_WEIGHTS)
        rows.append({
            "po_id": i,
            "supplier_id": supplier_id,
            "warehouse_id": random.choice(warehouse_ids),
            "product_id": product_id,
            "quantity": quantity,
            "unit_cost": unit_cost,
            "total_cost": round(unit_cost * quantity, 2),
            "order_date": order_date.date(),
            "expected_delivery_date": expected_delivery.date(),
            "status": status,
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 10. ORDERS
# --------------------------------------------------------------------------

def generate_orders(n: int, customers_df: pd.DataFrame, employees_df: pd.DataFrame,
                     warehouses_df: pd.DataFrame) -> pd.DataFrame:
    customer_ids = customers_df["customer_id"].to_numpy()
    employee_ids = employees_df["employee_id"].to_numpy()
    warehouse_ids = warehouses_df["warehouse_id"].to_numpy()
    wh_region_map = dict(zip(warehouses_df["warehouse_id"], warehouses_df["region_id"]))

    order_dates = random_dates_array(DATA_START, TODAY, n)
    cust_choice = np.random.choice(customer_ids, size=n)
    emp_choice = np.random.choice(employee_ids, size=n)
    wh_choice = np.random.choice(warehouse_ids, size=n)
    status_choice = np.random.choice(ORDER_STATUSES, size=n, p=ORDER_STATUS_WEIGHTS)
    payment_choice = np.random.choice(PAYMENT_METHODS, size=n, p=PAYMENT_METHOD_WEIGHTS)

    df = pd.DataFrame({
        "order_id": np.arange(1, n + 1),
        "customer_id": cust_choice,
        "employee_id": emp_choice,
        "warehouse_id": wh_choice,
        "region_id": [wh_region_map[w] for w in wh_choice],
        "order_date": [pd.Timestamp(d).date() for d in order_dates],
        "order_status": status_choice,
        "payment_method": payment_choice,
    })
    return df


# --------------------------------------------------------------------------
# 11. ORDER ITEMS
# --------------------------------------------------------------------------

def generate_order_items(orders_df: pd.DataFrame, products_df: pd.DataFrame,
                          min_rows: int) -> pd.DataFrame:
    product_ids = products_df["product_id"].to_numpy()
    product_price_map = dict(zip(products_df["product_id"], products_df["selling_price"]))

    order_ids = orders_df["order_id"].to_numpy()
    n_orders = len(order_ids)

    # ensure enough items: avg ~2.5 items per order to comfortably exceed min_rows
    items_per_order = np.random.randint(1, 5, size=n_orders)
    total_items = int(items_per_order.sum())
    if total_items < min_rows:
        # top up remaining orders with extra items
        deficit = min_rows - total_items
        boost_idx = np.random.choice(n_orders, size=deficit, replace=True)
        for idx in boost_idx:
            items_per_order[idx] += 1

    order_id_repeated = np.repeat(order_ids, items_per_order)
    total_rows = len(order_id_repeated)

    chosen_products = np.random.choice(product_ids, size=total_rows)
    quantities = np.random.randint(1, 6, size=total_rows)
    discounts = np.round(np.random.choice([0, 0, 0, 5, 10, 15, 20], size=total_rows) / 100, 2)

    unit_prices = np.array([product_price_map[p] for p in chosen_products])
    total_prices = np.round(unit_prices * quantities * (1 - discounts), 2)

    df = pd.DataFrame({
        "order_item_id": np.arange(1, total_rows + 1),
        "order_id": order_id_repeated,
        "product_id": chosen_products,
        "quantity": quantities,
        "unit_price": unit_prices,
        "discount_pct": discounts * 100,
        "total_price": total_prices,
    })
    return df


# --------------------------------------------------------------------------
# 12. PAYMENTS
# --------------------------------------------------------------------------

def generate_payments(orders_df: pd.DataFrame, order_items_df: pd.DataFrame) -> pd.DataFrame:
    order_totals = order_items_df.groupby("order_id")["total_price"].sum().reset_index()
    merged = orders_df.merge(order_totals, on="order_id", how="left")
    merged["total_price"] = merged["total_price"].fillna(0)

    n = len(merged)
    payment_status = np.where(
        merged["order_status"] == "Cancelled", "Failed",
        np.random.choice(["Success", "Success", "Success", "Pending", "Failed"], size=n)
    )

    order_dates = pd.to_datetime(merged["order_date"])
    payment_dates = order_dates + pd.to_timedelta(np.random.randint(0, 3, size=n), unit="D")

    df = pd.DataFrame({
        "payment_id": np.arange(1, n + 1),
        "order_id": merged["order_id"],
        "payment_date": payment_dates.dt.date,
        "amount": merged["total_price"].round(2),
        "payment_method": merged["payment_method"],
        "payment_status": payment_status,
    })
    return df


# --------------------------------------------------------------------------
# 13. SHIPMENTS
# --------------------------------------------------------------------------

def generate_shipments(orders_df: pd.DataFrame) -> pd.DataFrame:
    shippable = orders_df[orders_df["order_status"].isin(["Shipped", "Delivered"])].copy()
    n = len(shippable)

    order_dates = pd.to_datetime(shippable["order_date"])
    shipment_dates = order_dates + pd.to_timedelta(np.random.randint(0, 3, size=n), unit="D")
    expected_transit_days = np.random.randint(2, 7, size=n)
    expected_delivery = shipment_dates + pd.to_timedelta(expected_transit_days, unit="D")

    is_delayed = np.random.choice([True, False], size=n, p=[0.15, 0.85])
    delay_days = np.where(is_delayed, np.random.randint(1, 10, size=n), 0)
    actual_delivery = expected_delivery + pd.to_timedelta(delay_days, unit="D")

    delivery_status = np.where(
        shippable["order_status"].to_numpy() == "Delivered", "Delivered", "In Transit"
    )

    df = pd.DataFrame({
        "shipment_id": np.arange(1, n + 1),
        "order_id": shippable["order_id"].to_numpy(),
        "warehouse_id": shippable["warehouse_id"].to_numpy(),
        "shipment_date": shipment_dates.dt.date,
        "expected_delivery_date": expected_delivery.dt.date,
        "actual_delivery_date": np.where(
            delivery_status == "Delivered", actual_delivery.dt.date, None
        ),
        "carrier": np.random.choice(
            ["Delhivery", "Blue Dart", "Ekart", "DTDC", "India Post", "XpressBees"], size=n
        ),
        "delivery_status": delivery_status,
        "is_delayed": is_delayed,
    })
    return df


# --------------------------------------------------------------------------
# 14. RETURNS
# --------------------------------------------------------------------------

def generate_returns(orders_df: pd.DataFrame, order_items_df: pd.DataFrame) -> pd.DataFrame:
    delivered_orders = orders_df[orders_df["order_status"] == "Delivered"]["order_id"]
    return_rate = random.uniform(0.08, 0.10)
    n_return_orders = int(len(delivered_orders) * return_rate)
    returned_order_ids = np.random.choice(delivered_orders, size=n_return_orders, replace=False)

    # pick exactly one item per returned order
    items_indexed = order_items_df.set_index("order_id")
    rows = []
    return_id = 1
    for order_id in returned_order_ids:
        try:
            candidate_items = items_indexed.loc[[order_id]]
        except KeyError:
            continue
        item = candidate_items.sample(1).iloc[0]
        order_row = orders_df.loc[orders_df["order_id"] == order_id].iloc[0]
        return_date = pd.Timestamp(order_row["order_date"]) + timedelta(days=random.randint(2, 20))
        rows.append({
            "return_id": return_id,
            "order_id": int(order_id),
            "order_item_id": int(item["order_item_id"]),
            "product_id": int(item["product_id"]),
            "return_date": return_date.date(),
            "reason": random.choice(RETURN_REASONS),
            "refund_amount": round(float(item["total_price"]), 2),
            "return_status": np.random.choice(
                ["Approved", "Rejected", "Pending"], p=[0.75, 0.10, 0.15]
            ),
        })
        return_id += 1
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 15. PROMOTIONS
# --------------------------------------------------------------------------

def generate_promotions(n: int, categories_df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    category_ids = categories_df["category_id"].tolist()
    promo_names = ["Festive Bonanza", "Summer Sale", "Republic Day Offer", "Diwali Dhamaka",
                    "Monsoon Mania", "End of Season Sale", "New Year Blast", "Flash Sale",
                    "Big Billion Days", "Independence Day Sale", "Clearance Sale", "Holi Special"]
    for i in range(1, n + 1):
        start_date = random_date(DATA_START, TODAY - timedelta(days=15))
        end_date = start_date + timedelta(days=random.randint(3, 30))
        rows.append({
            "promotion_id": i,
            "promotion_name": f"{random.choice(promo_names)} {start_date.year}",
            "category_id": random.choice(category_ids),
            "discount_percent": random.choice([5, 10, 15, 20, 25, 30, 40, 50]),
            "start_date": start_date.date(),
            "end_date": end_date.date(),
        })
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 16. SALES TARGETS
# --------------------------------------------------------------------------

def generate_sales_targets(employees_df: pd.DataFrame, months: int = 12) -> pd.DataFrame:
    rows = []
    target_id = 1
    sales_employees = employees_df[employees_df["role"].isin(
        ["Sales Executive", "Regional Manager", "Warehouse Manager"])]

    month_list = [(TODAY.replace(day=1) - pd.DateOffset(months=i)) for i in range(months)]

    for _, emp in sales_employees.iterrows():
        for m in month_list:
            target_amount = random.randint(200000, 2000000)
            achievement_ratio = random.uniform(0.55, 1.25)
            rows.append({
                "target_id": target_id,
                "employee_id": emp["employee_id"],
                "region_id": emp["region_id"],
                "month": m.month,
                "year": m.year,
                "target_amount": target_amount,
                "achieved_amount": round(target_amount * achievement_ratio, 2),
            })
            target_id += 1
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# MAIN
# --------------------------------------------------------------------------

def main():
    print("=" * 70)
    print("Retail Supply Chain Analytics - Synthetic Data Generation")
    print("=" * 70)

    print("\n[1/16] Generating regions...")
    regions_df = generate_regions()
    save_csv(regions_df, "regions")

    print("\n[2/16] Generating categories...")
    categories_df = generate_categories()
    save_csv(categories_df, "categories")

    print("\n[3/16] Generating suppliers...")
    suppliers_df = generate_suppliers(100, regions_df)
    save_csv(suppliers_df, "suppliers")

    print("\n[4/16] Generating warehouses...")
    warehouses_df = generate_warehouses(15, regions_df)
    save_csv(warehouses_df, "warehouses")

    print("\n[5/16] Generating employees...")
    employees_df = generate_employees(200, warehouses_df, regions_df)
    save_csv(employees_df, "employees")

    print("\n[6/16] Generating customers (this may take a moment)...")
    customers_df = generate_customers(50000, regions_df)
    save_csv(customers_df, "customers")

    print("\n[7/16] Generating products...")
    products_df = generate_products(500, categories_df, suppliers_df)
    save_csv(products_df, "products")

    print("\n[8/16] Generating inventory...")
    inventory_df = generate_inventory(warehouses_df, products_df)
    save_csv(inventory_df, "inventory")

    print("\n[9/16] Generating purchase orders...")
    purchase_orders_df = generate_purchase_orders(5000, suppliers_df, warehouses_df, products_df)
    save_csv(purchase_orders_df, "purchase_orders")

    print("\n[10/16] Generating orders...")
    orders_df = generate_orders(100000, customers_df, employees_df, warehouses_df)
    save_csv(orders_df, "orders")

    print("\n[11/16] Generating order items...")
    order_items_df = generate_order_items(orders_df, products_df, min_rows=250000)
    save_csv(order_items_df, "order_items")

    print("\n[12/16] Generating payments...")
    payments_df = generate_payments(orders_df, order_items_df)
    save_csv(payments_df, "payments")

    print("\n[13/16] Generating shipments...")
    shipments_df = generate_shipments(orders_df)
    save_csv(shipments_df, "shipments")

    print("\n[14/16] Generating returns...")
    returns_df = generate_returns(orders_df, order_items_df)
    save_csv(returns_df, "returns")

    print("\n[15/16] Generating promotions...")
    promotions_df = generate_promotions(20, categories_df)
    save_csv(promotions_df, "promotions")

    print("\n[16/16] Generating sales targets...")
    sales_targets_df = generate_sales_targets(employees_df, months=12)
    save_csv(sales_targets_df, "sales_targets")

    print("\n" + "=" * 70)
    print("Data generation complete. All CSV files saved in data/raw/")
    print("=" * 70)

    # quick sanity summary
    return_rate = len(returns_df) / max(1, len(orders_df[orders_df["order_status"] == "Delivered"]))
    delay_rate = shipments_df["is_delayed"].mean()
    print(f"\nSanity checks:")
    print(f"  Return rate (of delivered orders): {return_rate:.2%}")
    print(f"  Shipment delay rate:                {delay_rate:.2%}")
    print(f"  cost_price < selling_price for all products: "
          f"{(products_df['cost_price'] < products_df['selling_price']).all()}")


if __name__ == "__main__":
    main()