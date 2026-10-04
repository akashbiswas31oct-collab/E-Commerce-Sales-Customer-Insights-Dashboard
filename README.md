# E-Commerce Sales & Customer Insights Dashboard

## 1. Project Overview

This project analyzes e-commerce sales and customer data to identify
revenue trends, customer behavior, product performance, and refund patterns.

The project uses Python for data cleaning and analysis and Streamlit for
building an interactive dashboard.

---

## 2. Objectives

The main objectives of this project are:

- Analyze overall e-commerce sales performance.
- Calculate important business KPIs.
- Identify monthly sales trends.
- Analyze customer purchasing behavior.
- Identify repeat and high-value customers.
- Analyze product and category performance.
- Identify products with high refund rates.
- Build an interactive business dashboard.

---

## 3. Dataset

The project uses five CSV files:

### orders.csv

Contains transaction-level order information.

Important fields:

- `order_id`
- `customer id`
- `product_id`
- `month_idx`
- `quantity`
- `unit_price`
- `revenue`
- `refunded`

### customers.csv

Contains customer information such as customer ID and region.

### products.csv

Contains product information including:

- Product ID
- Product name
- Category
- Base price

### locations.csv

Contains geographic/region information.

### months.csv

Contains the mapping between `month_idx` and the corresponding month label.

---

## 4. Project Structure

```text
ecommerce-sales-dashboard/
│
├── data/
│   ├── orders.csv
│   ├── customers.csv
│   ├── products.csv
│   ├── locations.csv
│   └── months.csv
│
├── src/
│   ├── cleaning.py
│   ├── kpis.py
│   ├── sales_analysis.py
│   ├── customer_analysis.py
│   └── product_analysis.py
│
├── app.py
├── requirements.txt
└── README.md