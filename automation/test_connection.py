import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="retail_supply_chain",
        user="postgres",
        password="Hridyum@123",
        port=5432
    )

    print("✅ Connected Successfully!")

    conn.close()

except Exception as e:
    print(e)