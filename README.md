# 🚕 NYC Taxi ETL & Analytics Pipeline

## 📌 Project Overview

This project implements an end-to-end ETL pipeline that ingests NYC Yellow Taxi trip data (Parquet format), applies structured data cleaning and transformation rules, loads the processed data into PostgreSQL, and exposes analytical SQL queries for business insights.

The project demonstrates both Data Engineering and Data Analysis capabilities:

- Building a modular ETL pipeline (Extract, Transform, Load)
- Designing and managing relational database schemas
- Implementing performance optimizations using indexes
- Writing business-focused analytical SQL queries
- Structuring a clean, production-style project layout

---

## 🏗 System Architecture

Parquet File  
→ extract.py  
→ transform.py  
→ load.py  
→ PostgreSQL (nyc_taxi schema)  
→ Analytics Queries & Views  

---

## 🛠 Tech Stack

- Python  
- Pandas  
- PostgreSQL  
- SQL  
- Psycopg2  
- Parquet  

---

## 📂 Project Structure


---

## 🗄 Database Design

Schema: `nyc_taxi`  
Table: `trips`

Core columns include:

- tpep_pickup_datetime (timestamp)
- tpep_dropoff_datetime (timestamp)
- passenger_count (integer)
- trip_distance (float)
- pickup_location_id (integer)
- dropoff_location_id (integer)
- payment_type (integer)
- fare_amount (float)
- total_amount (float)

The schema is designed to support time-series analysis, revenue analytics, and demand analysis.

---

## 🧹 Data Cleaning & Transformation Rules

The following transformations are applied during the Transform phase:

- Removed rows with null pickup or dropoff timestamps
- Removed trips where:
  - trip_distance ≤ 0
  - total_amount ≤ 0
- Standardized column names to snake_case
- Ensured proper numeric and datetime data types
- Prevented division-by-zero errors for fare-per-mile calculations
- Preserved only relevant analytical fields

These steps ensure reliable, analysis-ready data before loading into PostgreSQL.

---

## ⚙ ETL Pipeline Breakdown

### 1. Extract
- Reads Parquet file using Pandas
- Loads raw data into a DataFrame

### 2. Transform
- Applies cleaning rules
- Casts data types
- Validates required fields
- Returns a cleaned DataFrame ready for insertion

### 3. Load
- Connects to PostgreSQL
- Inserts cleaned records into `nyc_taxi.trips`
- Uses bulk insert for performance efficiency

---
