# 🛒 Retail Supply Chain Analytics System

An end-to-end Data Analytics project built using PostgreSQL, Python, SQL, and Excel to simulate a real-world retail supply chain and generate business insights.

---

## 📌 Project Overview

This project models the operations of a retail company by managing customers, products, suppliers, warehouses, inventory, orders, and shipments.

The system demonstrates the complete analytics workflow:

- Database Design
- Data Generation
- ETL Pipeline
- SQL Analytics
- Business Reporting
- Excel Dashboard

---

## 🚀 Tech Stack

- PostgreSQL
- Python
- Pandas
- Psycopg2
- SQL
- Microsoft Excel

---

## 📂 Project Structure

```
Retail-Supply-Chain-Analytics
│
├── automation/
├── database/
├── sql/
├── data/
├── excel/
├── screenshots/
├── README.md
└── requirements.txt
```

---

## ✨ Features

- Normalized relational database
- Automated ETL pipeline using Python
- 100,000+ simulated transactional records
- Advanced SQL queries
- Common Table Expressions (CTEs)
- Window Functions
- Database Views
- Performance Optimization using Indexes
- Interactive Excel Dashboard

---

## 📊 Dashboard

![Dashboard](screenshots/dashboard.png)

---

## 📈 Business Insights

The dashboard provides insights into:

- Monthly Revenue Trend
- Revenue by Region
- Revenue by Product Category
- Top 10 Products
- Top 10 Customers

---

## 📁 SQL Features Demonstrated

- Joins
- Aggregate Functions
- GROUP BY
- HAVING
- Subqueries
- Views
- CTEs
- Window Functions
- Indexing

---

## ⚙️ How to Run

1. Create a PostgreSQL database.
2. Execute `database/schema.sql`.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run:

```bash
python automation/generate_data.py
python automation/import_data.py
```

5. Execute SQL scripts inside the `sql/` folder.

6. Open `excel/Retail_Dashboard.xlsx`.

---

## 👨‍💻 Author

**Hridyum Bindal**

Electronics & Communication Engineering  
Thapar Institute of Engineering & Technology
