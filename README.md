<div align="center">

# 🛒 E-Commerce Sales & Customer Insights Dashboard

### A Data Analytics Project Using Python, Pandas, Plotly & Streamlit

<p>
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas">
  <img src="https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge&logo=plotly">
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit">
</p>

<p>
  <b>Interactive dashboard for analyzing e-commerce sales, customer behavior,
  product performance and refund patterns.</b>
</p>

</div>

---

## 📌 Project Overview

The **E-Commerce Sales & Customer Insights Dashboard** is a data analytics project designed to transform raw e-commerce transaction data into meaningful business insights.

The project combines order, customer, product, location and monthly data to analyze:

- 💰 Sales performance
- 👥 Customer behavior
- 🛍️ Product performance
- 📦 Refund patterns
- 🌎 Regional performance
- 📈 Monthly sales trends
- 🔁 Repeat customer behavior
- ⭐ High-value customer segments

An interactive dashboard was developed using **Streamlit** and **Plotly** to allow users to explore the data through filters and visualizations.

---

# 🎯 Objectives

The main objectives of this project are:

<table>
<tr>
<td width="50%">

### 📊 Sales Analysis

- Analyze monthly revenue
- Track order volume
- Calculate Average Order Value
- Identify revenue growth patterns

</td>

<td width="50%">

### 👥 Customer Analysis

- Identify repeat customers
- Analyze customer revenue
- Segment customers by value
- Identify high-value customers

</td>
</tr>

<tr>
<td>

### 🛍️ Product Analysis

- Identify top-performing products
- Compare product categories
- Analyze units sold
- Identify underperforming products

</td>

<td>

### 🔄 Refund Analysis

- Calculate refund rate
- Identify products with high refund rates
- Analyze refund amounts
- Identify potential problem products

</td>
</tr>
</table>

---

# 🗂️ Dataset

The project uses five CSV files.

| File | Description |
|---|---|
| `orders.csv` | Order transactions and revenue information |
| `customers.csv` | Customer information |
| `products.csv` | Product and category information |
| `locations.csv` | Regional/location information |
| `months.csv` | Monthly time information |

### Dataset Statistics

<table>
<tr>
<td align="center">
<h3>14,164</h3>
Orders
</td>

<td align="center">
<h3>4,000</h3>
Customer Records
</td>

<td align="center">
<h3>35</h3>
Products
</td>

<td align="center">
<h3>4</h3>
Regions
</td>

<td align="center">
<h3>18</h3>
Months
</td>
</tr>
</table>

**Time Period:** April 2025 – September 2026

**Product Categories:**

- Apparel
- Beauty
- Books
- Electronics
- Home & Kitchen
- Sports & Outdoors
- Toys & Games

---

# 🧹 Data Cleaning & Validation

Before performing analysis, the datasets were cleaned and validated.

### Data Cleaning

- Removed duplicate order records
- Handled missing values
- Validated positive quantities
- Validated positive unit prices
- Standardized refund values
- Cleaned customer and product information
- Removed invalid records

### Revenue Validation

Revenue was validated using:

```text
Revenue = Quantity × Unit Price
