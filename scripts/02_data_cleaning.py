"""
E-Commerce Data Cleaning Script
Handles missing values, removes duplicates, and prepares data for analysis
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime

print("=" * 70)
print("E-COMMERCE DATA CLEANING SCRIPT")
print("=" * 70)

# ==============================
# Setup Paths (Robust)
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent
input_path = BASE_DIR / "data" / "raw_ecommerce_data.csv"
output_path = BASE_DIR / "data" / "cleaned_ecommerce_data.csv"

# ==============================
# Load Data
# ==============================

print("\n📂 Loading raw data...")
df = pd.read_csv(input_path)
initial_rows = len(df)

print(f"   ✓ Loaded {initial_rows:,} records")
print(f"   ✓ Columns: {list(df.columns)}")

# ==============================
# Initial Data Quality Assessment
# ==============================

print("\n" + "=" * 70)
print("INITIAL DATA QUALITY ASSESSMENT")
print("=" * 70)

print("\n❌ Missing Values Detected:")
missing_summary = df.isnull().sum()
for col in df.columns:
    if missing_summary[col] > 0:
        pct = (missing_summary[col] / len(df)) * 100
        print(f"   • {col}: {missing_summary[col]:,} ({pct:.2f}%)")

total_missing = df.isnull().sum().sum()
print(f"\n   • Total missing values: {total_missing:,}")

duplicates = df.duplicated(subset=['transaction_id']).sum()
print(f"\n🔄 Duplicate transaction IDs: {duplicates:,}")

print("\n📋 Current Data Types:")
print(df.dtypes)

# ==============================
# Start Cleaning
# ==============================

print("\n" + "=" * 70)
print("STARTING DATA CLEANING PROCESS")
print("=" * 70)

# 1️⃣ Convert Date Column
print("\n1️⃣ Converting transaction_date to datetime...")
df['transaction_date'] = pd.to_datetime(df['transaction_date'])
print("   ✓ Date conversion complete")

# 2️⃣ Handle Missing Values
print("\n2️⃣ Handling missing values...")

if df['payment_method'].isnull().any():
    mode_payment = df['payment_method'].mode()[0]
    missing_payment = df['payment_method'].isnull().sum()
    df['payment_method'] = df['payment_method'].fillna(mode_payment)
    print(f"   ✓ Filled {missing_payment:,} missing payment_method with '{mode_payment}'")

if df['shipping_method'].isnull().any():
    mode_shipping = df['shipping_method'].mode()[0]
    missing_shipping = df['shipping_method'].isnull().sum()
    df['shipping_method'] = df['shipping_method'].fillna(mode_shipping)
    print(f"   ✓ Filled {missing_shipping:,} missing shipping_method with '{mode_shipping}'")

if df['country'].isnull().any():
    mode_country = df['country'].mode()[0]
    missing_country = df['country'].isnull().sum()
    df['country'] = df['country'].fillna(mode_country)
    print(f"   ✓ Filled {missing_country:,} missing country with '{mode_country}'")

if df['discount'].isnull().any():
    missing_discount = df['discount'].isnull().sum()
    df['discount'] = df['discount'].fillna(0)
    print(f"   ✓ Filled {missing_discount:,} missing discount values with 0")

remaining_missing = df.isnull().sum().sum()
if remaining_missing == 0:
    print("\n   ✅ All missing values handled successfully")
else:
    print(f"\n   ⚠️  {remaining_missing} missing values still remain")

# 3️⃣ Remove Duplicates
print("\n3️⃣ Removing duplicate records...")
df_before = len(df)
df = df.drop_duplicates(subset=['transaction_id'], keep='first')
df_after = len(df)
duplicates_removed = df_before - df_after

print(f"   ✓ Removed {duplicates_removed:,} duplicate records")

# 4️⃣ Validation Checks
print("\n4️⃣ Performing data validation...")

negative_quantity = (df['quantity'] < 0).sum()
negative_price = (df['unit_price'] < 0).sum()
negative_total = (df['total_amount'] < 0).sum()

if negative_quantity == 0 and negative_price == 0 and negative_total == 0:
    print("   ✓ No negative values found")
else:
    print("   ⚠️ Negative values detected")

# Check calculation consistency
df['calculated_total'] = df['unit_price'] * df['quantity']
df['total_diff'] = abs(df['total_amount'] - df['calculated_total'])
inconsistent = (df['total_diff'] > 0.01).sum()

if inconsistent == 0:
    print("   ✓ Price calculations are consistent")
else:
    print(f"   ⚠️ {inconsistent} inconsistent price calculations found")

df = df.drop(columns=['calculated_total', 'total_diff'])

# 5️⃣ Derived Features
print("\n5️⃣ Creating derived features...")

df['year'] = df['transaction_date'].dt.year
df['month'] = df['transaction_date'].dt.month
df['quarter'] = df['transaction_date'].dt.quarter
df['day_of_week'] = df['transaction_date'].dt.day_name()
df['month_name'] = df['transaction_date'].dt.month_name()

df['revenue'] = df['total_amount']

df = df.sort_values('transaction_date').reset_index(drop=True)

print("   ✓ Derived features added and data sorted")

# 6️⃣ Save Cleaned Data
print("\n6️⃣ Saving cleaned dataset...")
df.to_csv(output_path, index=False)
print(f"   ✓ Saved to: {output_path}")

# ==============================
# Final Summary
# ==============================

print("\n" + "=" * 70)
print("✅ DATA CLEANING COMPLETE")
print("=" * 70)

print(f"\n📊 Cleaning Summary:")
print(f"   • Initial records: {initial_rows:,}")
print(f"   • Final records: {len(df):,}")
print(f"   • Records removed: {initial_rows - len(df):,}")
print(f"   • Missing values handled: {total_missing:,}")
print(f"   • Duplicates removed: {duplicates_removed:,}")

print(f"\n📅 Date Range:")
print(f"   • Start: {df['transaction_date'].min().strftime('%Y-%m-%d')}")
print(f"   • End: {df['transaction_date'].max().strftime('%Y-%m-%d')}")
print(f"   • Duration: {(df['transaction_date'].max() - df['transaction_date'].min()).days} days")

print(f"\n💰 Revenue Summary:")
print(f"   • Total revenue: ${df['revenue'].sum():,.2f}")
print(f"   • Average transaction value: ${df['revenue'].mean():,.2f}")
print(f"   • Median transaction value: ${df['revenue'].median():,.2f}")

print(f"\n👥 Customer Summary:")
print(f"   • Unique customers: {df['customer_id'].nunique():,}")
print(f"   • Avg transactions per customer: {len(df) / df['customer_id'].nunique():.2f}")

print(f"\n📦 Product Summary:")
print(f"   • Unique products: {df['product_name'].nunique():,}")
print(f"   • Product categories: {df['category'].nunique()}")

print("\n✅ Cleaned dataset ready for analysis!")
print("=" * 70)

print("\n📋 Sample of Cleaned Data (first 5 rows):")
print(df.head())

print("\n📋 Data Types After Cleaning:")
print(df.dtypes)

