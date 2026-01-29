# Revenue-Leakage-Analytics
End-to-End Data Analytics Project (Python | SQL | Power BI)
Project Overview

This project analyzes revenue leakage in a retail business using sales transaction data.
Revenue leakage can occur due to high discounts, delayed deliveries, and negative profits.
The goal of this project is to identify where and why revenue is being lost and present insights through an executive Power BI dashboard.
 
Business Problem

Even with strong sales volume, businesses may lose revenue due to:

Excessive discounting

Delivery delays impacting customer satisfaction

Orders generating negative profit

This project quantifies those losses and highlights high-risk areas across:

Delivery speed

Products

Regions

Tech Stack

Python (Pandas) – Data cleaning & feature engineering

SQL (MySQL) – KPI analysis & aggregations

Power BI – Interactive executive dashboard

 Project Workflow

Raw sales data ingested from CSV

Data cleaned and transformed using Python

Leakage metrics engineered (discount, delay, profit leakage)

Cleaned data loaded into MySQL

KPIs calculated using SQL queries

Final insights visualized in Power BI

 Python – Data Cleaning & Feature Engineering

Key transformations performed:

Date parsing and validation

Delivery duration calculation

Leakage component calculations:

Discount Loss

Delay Loss

Profit Leakage

Final Total Revenue Leakage metric creation

 File: python/data_cleaning.py

Leakage Logic
discount_loss = Sales × Discount
delay_loss = 5% of Sales (if delivery_days > 5)
profit_leakage = Absolute value of negative profit
total_leakage = discount_loss + delay_loss + profit_leakage


Cleaned dataset exported as:

data/cleaned/sales_clean.csv

🗄 SQL – KPI & Insight Queries

Database: revenue_analysis
Table: sales

 File: sql/revenue_leakage_queries.sql

Key KPIs

Total Sales

Total Revenue Leakage

Leakage Percentage

Sample Query
SELECT
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(total_leakage), 2) AS total_leakage,
    ROUND(SUM(total_leakage) / SUM(Sales) * 100, 2) AS leakage_pct
FROM sales;

Insights Generated

Revenue leakage by Region

Top 10 Products causing leakage

Leakage by Delivery Speed

 Power BI Dashboard

An executive dashboard was built with the following visuals:

KPI Cards

Total Sales: 2.27M

Total Leakage: 494.58K

Leakage %: 21.76%

Total Orders: 4,931

Key Visuals

Revenue Leakage by Delivery Speed

Top Products Causing Leakage

Revenue Leakage by Region

 Dashboard Preview:


 Key Insights

~22% of total revenue identified as leakage

Medium delivery delays contribute the highest leakage

Specific products and regions disproportionately impact revenue loss

Operational improvements can significantly reduce leakage

Repository Structure
Revenue-Leakage-Analytics
│
├── python
│   └── data_cleaning.py
│
├── sql
│   └── revenue_leakage_queries.sql
│
├── powerbi
│   └── dashboard.png
│
└── README.md

 Outcome

This project demonstrates an end-to-end analytics workflow, combining data engineering, SQL analysis, and business-focused visualization to support data-driven decision making.

 Author

Anurag Singh
Aspiring Data Analyst | Python | SQL | Power BI
