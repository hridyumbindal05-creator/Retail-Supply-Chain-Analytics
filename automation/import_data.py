"""
import_data.py
================
Retail Supply Chain Analytics System - PostgreSQL Data Loader

Reads every CSV generated in data/raw/ (see generate_data.py) and loads
them into PostgreSQL tables in the correct foreign-key dependency order,
inside a single transaction (commit on full success, rollback on any
failure).

Author: Senior PostgreSQL / Python ETL Developer
"""

import os
import sys

import pandas as pd
import psycopg2
from psycopg2 import extras, sql

# --------------------------------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------------------------------

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "retail_supply_chain",
    "user": "postgres",
    "password": "Hridyum@123",  # TODO: fill in your PostgreSQL password here
}

DATA_DIR = os.path.join("data", "raw")

# --------------------------------------------------------------------------
# TABLE IMPORT ORDER (parents before children, respecting FK dependencies)
# --------------------------------------------------------------------------

TABLE_IMPORT_ORDER = [
    "regions",
    "categories",
    "suppliers",
    "warehouses",
    "employees",
    "customers",
    "products",
    "inventory",
    "purchase_orders",
    "promotions",
    "orders",
    "order_items",
    "payments",
    "shipments",
    "returns",
    "sales_targets",
]

BATCH_SIZE = 5000  # rows per execute_values batch, tune as needed


# --------------------------------------------------------------------------
# HELPERS
# --------------------------------------------------------------------------

def get_connection():
    """Open and return a new PostgreSQL connection."""
    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        dbname=DB_CONFIG["dbname"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
    )
    conn.autocommit = False
    return conn


def load_csv_as_dataframe(table_name: str) -> pd.DataFrame:
    """Read a table's CSV file from data/raw/ into a pandas DataFrame."""
    csv_path = os.path.join(DATA_DIR, f"{table_name}.csv")

    if not os.path.exists(csv_path):
        raise FileNotFoundError(
            f"CSV file not found for table '{table_name}': {csv_path}"
        )

    df = pd.read_csv(csv_path, keep_default_na=True)

    df = df.astype(object)

    df = df.where(pd.notnull(df), None)

    return df

def import_table(cursor, table_name: str) -> int:
    """
    Load a single CSV into its corresponding PostgreSQL table using
    batched execute_values inserts. Returns the number of rows inserted.
    """
    df = load_csv_as_dataframe(table_name)

    if df.empty:
        print(f"  [SKIP] {table_name}: CSV is empty, nothing to import.")
        return 0

    columns = list(df.columns)

    records = []
    for row in df.itertuples(index=False, name=None):
        clean_row = []

        for value in row:
            if hasattr(value, "item"):
                value = value.item()
            clean_row.append(value)

        records.append(tuple(clean_row))

    insert_query = sql.SQL(
        "INSERT INTO {table} ({fields}) VALUES %s"
    ).format(
        table=sql.Identifier(table_name),
        fields=sql.SQL(", ").join(map(sql.Identifier, columns)),
    )

    total_rows = len(records)

    for start in range(0, total_rows, BATCH_SIZE):
        batch = records[start:start + BATCH_SIZE]
        extras.execute_values(
            cursor,
            insert_query,
            batch,
            page_size=BATCH_SIZE,
        )

    return total_rows




# --------------------------------------------------------------------------
# MAIN ETL PROCESS
# --------------------------------------------------------------------------

def main():
    print("=" * 70)
    print("Retail Supply Chain Analytics - PostgreSQL Data Import")
    print("=" * 70)

    conn = None
    cursor = None

    try:
        print(f"\nConnecting to PostgreSQL database "
              f"'{DB_CONFIG['dbname']}' at {DB_CONFIG['host']}:{DB_CONFIG['port']} ...")
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
TRUNCATE TABLE
sales_targets,
returns,
shipments,
payments,
order_items,
orders,
promotions,
purchase_orders,
inventory,
products,
customers,
employees,
warehouses,
suppliers,
categories,
regions
RESTART IDENTITY CASCADE;
""")
        print("Connection established successfully.\n")

        total_imported = 0

        for idx, table_name in enumerate(TABLE_IMPORT_ORDER, start=1):
            print(f"[{idx}/{len(TABLE_IMPORT_ORDER)}] Importing table: {table_name} ...")
            try:
                rows_imported = import_table(cursor, table_name)
                total_imported += rows_imported
                print(f"  [OK] {table_name}: {rows_imported:,} rows imported.\n")
            except FileNotFoundError as fnf_err:
                print(f"  [ERROR] {fnf_err}")
                raise
            except Exception as table_err:
                print(f"  [ERROR] Failed importing table '{table_name}': {table_err}")
                raise

        # All tables imported successfully -> commit the whole transaction
        conn.commit()
        print("=" * 70)
        print(f"SUCCESS: All {len(TABLE_IMPORT_ORDER)} tables imported "
              f"({total_imported:,} total rows). Transaction committed.")
        print("=" * 70)

    except Exception as e:
        print("\n" + "=" * 70)
        print(f"IMPORT FAILED: {e}")
        if conn is not None:
            try:
                conn.rollback()
                print("Transaction rolled back. No changes were committed.")
            except Exception as rollback_err:
                print(f"Additionally failed to roll back: {rollback_err}")
        print("=" * 70)
        sys.exit(1)

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()