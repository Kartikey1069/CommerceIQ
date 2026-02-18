-- =====================================================
-- E-Commerce Database Schema (SQLite)
-- =====================================================

PRAGMA foreign_keys = OFF;

-- Drop table if exists
DROP TABLE IF EXISTS transactions;

-- =====================================================
-- Create Table
-- =====================================================

CREATE TABLE transactions (
    transaction_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    transaction_date DATE NOT NULL,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    discount REAL DEFAULT 0 CHECK (discount >= 0),
    total_amount REAL NOT NULL CHECK (total_amount >= 0),
    payment_method TEXT,
    shipping_method TEXT,
    country TEXT,
    year INTEGER,
    month INTEGER,
    quarter INTEGER,
    day_of_week TEXT,
    month_name TEXT,
    revenue REAL NOT NULL CHECK (revenue >= 0)
);

-- =====================================================
-- Import Cleaned Data
-- =====================================================
-- IMPORTANT:
-- Run SQLite from project root directory:
-- sqlite3 ecommerce.db < sql/schema.sql

.mode csv
.import data/cleaned_ecommerce_data.csv transactions

-- If header row gets imported (depends on SQLite version)
DELETE FROM transactions WHERE transaction_id = 'transaction_id';

-- =====================================================
-- Indexes for Performance
-- =====================================================

CREATE INDEX idx_customer ON transactions(customer_id);
CREATE INDEX idx_date ON transactions(transaction_date);
CREATE INDEX idx_category ON transactions(category);
CREATE INDEX idx_year_month ON transactions(year, month);

-- =====================================================
-- Verification
-- =====================================================

SELECT 'Data Import Summary:';

SELECT 
    COUNT(*) AS total_records,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(DISTINCT product_name) AS unique_products,
    MIN(transaction_date) AS earliest_date,
    MAX(transaction_date) AS latest_date,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM transactions;

