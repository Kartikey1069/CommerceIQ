"""
E-Commerce Exploratory Data Analysis (EDA)
Analyzes trends, patterns, and creates visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")

# ==============================
# Setup
# ==============================

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["font.size"] = 10

print("=" * 70)
print("E-COMMERCE EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# Robust paths
BASE_DIR = Path(__file__).resolve().parent.parent
input_path = BASE_DIR / "data" / "cleaned_ecommerce_data.csv"
viz_path = BASE_DIR / "visualizations"
viz_path.mkdir(exist_ok=True)

# ==============================
# Load Data
# ==============================

print("\n📂 Loading cleaned data...")
df = pd.read_csv(input_path)
df["transaction_date"] = pd.to_datetime(df["transaction_date"])
print(f"   ✓ Loaded {len(df):,} records")

# ==============================
# 1. REVENUE ANALYSIS
# ==============================

print("\n" + "=" * 70)
print("1️⃣  REVENUE ANALYSIS")
print("=" * 70)

total_revenue = df["revenue"].sum()
avg_transaction = df["revenue"].mean()
median_transaction = df["revenue"].median()

print(f"\n💰 Total Revenue: ${total_revenue:,.2f}")
print(f"   Average Transaction: ${avg_transaction:,.2f}")
print(f"   Median Transaction: ${median_transaction:,.2f}")

revenue_by_year = df.groupby("year")["revenue"].sum()

print("\n📊 Revenue by Year:")
for year, revenue in revenue_by_year.items():
    print(f"   • {year}: ${revenue:,.2f}")

yoy_growth = None
if len(revenue_by_year) > 1:
    yoy_growth = (
        (revenue_by_year.iloc[-1] - revenue_by_year.iloc[-2])
        / revenue_by_year.iloc[-2]
    ) * 100
    print(f"\n📈 Year-over-Year Growth: {yoy_growth:.2f}%")

monthly_revenue = df.groupby(df["transaction_date"].dt.to_period("M"))["revenue"].sum()

plt.figure(figsize=(14, 6))
monthly_revenue.plot(marker="o", linewidth=2)
plt.title("Monthly Revenue Trend (2023-2024)", fontsize=16)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(viz_path / "01_monthly_revenue_trend.png", dpi=300)
plt.close()

# ==============================
# 2. CATEGORY ANALYSIS
# ==============================

print("\n" + "=" * 70)
print("2️⃣  PRODUCT CATEGORY ANALYSIS")
print("=" * 70)

category_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
category_transactions = df.groupby("category").size()

print("\n📦 Revenue by Category:")
for cat, revenue in category_revenue.items():
    pct = (revenue / total_revenue) * 100
    print(f"   • {cat}: ${revenue:,.2f} ({pct:.1f}%)")

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

axes[0].barh(category_revenue.index, category_revenue.values)
axes[0].set_title("Revenue by Category")

axes[1].barh(category_transactions.index, category_transactions.values)
axes[1].set_title("Transactions by Category")

plt.tight_layout()
plt.savefig(viz_path / "02_category_performance.png", dpi=300)
plt.close()

# ==============================
# 3. CUSTOMER ANALYSIS
# ==============================

print("\n" + "=" * 70)
print("3️⃣  CUSTOMER ANALYSIS")
print("=" * 70)

unique_customers = df["customer_id"].nunique()
transactions_per_customer = df.groupby("customer_id").size()
revenue_per_customer = df.groupby("customer_id")["revenue"].sum()

repeat_customers = (transactions_per_customer > 1).sum()
repeat_customer_rate = (repeat_customers / unique_customers) * 100

repeat_ids = transactions_per_customer[transactions_per_customer > 1].index
repeat_revenue = df[df["customer_id"].isin(repeat_ids)]["revenue"].sum()
repeat_revenue_pct = (repeat_revenue / total_revenue) * 100

print(f"\n👥 Total Customers: {unique_customers:,}")
print(f"   Repeat Customers: {repeat_customers:,} ({repeat_customer_rate:.1f}%)")
print(f"   Revenue from Repeat Customers: {repeat_revenue_pct:.1f}%")

avg_clv = revenue_per_customer.mean()
median_clv = revenue_per_customer.median()

print(f"\n💎 Average CLV: ${avg_clv:,.2f}")
print(f"   Median CLV: ${median_clv:,.2f}")

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
axes[0].hist(transactions_per_customer, bins=50)
axes[0].set_title("Transactions per Customer")

axes[1].hist(revenue_per_customer, bins=50)
axes[1].set_title("Customer Lifetime Value")

plt.tight_layout()
plt.savefig(viz_path / "03_customer_analysis.png", dpi=300)
plt.close()

# ==============================
# 4. TOP PRODUCTS
# ==============================

print("\n" + "=" * 70)
print("4️⃣  TOP PRODUCTS ANALYSIS")
print("=" * 70)

top_products = (
    df.groupby("product_name")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

for i, (product, revenue) in enumerate(top_products.items(), 1):
    print(f"{i}. {product}: ${revenue:,.2f}")

plt.figure(figsize=(12, 8))
plt.barh(top_products.index, top_products.values)
plt.title("Top 10 Products by Revenue")
plt.tight_layout()
plt.savefig(viz_path / "04_top_products.png", dpi=300)
plt.close()

# ==============================
# 5. PAYMENT & SHIPPING
# ==============================

print("\n" + "=" * 70)
print("5️⃣  PAYMENT & SHIPPING ANALYSIS")
print("=" * 70)

payment_dist = df["payment_method"].value_counts()
shipping_dist = df["shipping_method"].value_counts()

print("\n💳 Payment Distribution:")
print(payment_dist)

print("\n🚚 Shipping Distribution:")
print(shipping_dist)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

axes[0].pie(payment_dist.values, labels=payment_dist.index, autopct="%1.1f%%")
axes[0].set_title("Payment Methods")

axes[1].pie(shipping_dist.values, labels=shipping_dist.index, autopct="%1.1f%%")
axes[1].set_title("Shipping Methods")

plt.tight_layout()
plt.savefig(viz_path / "05_payment_shipping.png", dpi=300)
plt.close()

# ==============================
# 6. GEOGRAPHIC ANALYSIS
# ==============================

print("\n" + "=" * 70)
print("6️⃣  GEOGRAPHIC ANALYSIS")
print("=" * 70)

country_revenue = df.groupby("country")["revenue"].sum().sort_values(ascending=False)

for country, revenue in country_revenue.items():
    pct = (revenue / total_revenue) * 100
    print(f"   • {country}: ${revenue:,.2f} ({pct:.1f}%)")

plt.figure(figsize=(12, 6))
plt.bar(country_revenue.index, country_revenue.values)
plt.title("Revenue by Country")
plt.tight_layout()
plt.savefig(viz_path / "06_geographic_distribution.png", dpi=300)
plt.close()

# ==============================
# 7. DAY OF WEEK ANALYSIS
# ==============================

print("\n" + "=" * 70)
print("7️⃣  SEASONAL ANALYSIS")
print("=" * 70)

dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
dow_revenue = df.groupby("day_of_week")["revenue"].sum().reindex(dow_order)

for day, revenue in dow_revenue.items():
    print(f"   • {day}: ${revenue:,.2f}")

plt.figure(figsize=(12, 6))
plt.bar(dow_revenue.index, dow_revenue.values)
plt.xticks(rotation=45)
plt.title("Revenue by Day of Week")
plt.tight_layout()
plt.savefig(viz_path / "07_day_of_week.png", dpi=300)
plt.close()

# ==============================
# FINAL SUMMARY
# ==============================

print("\n" + "=" * 70)
print("✅ EXPLORATORY DATA ANALYSIS COMPLETE")
print("=" * 70)

print(f"\n📊 Key Insights:")
print(f"   • Total Revenue: ${total_revenue:,.2f}")
if yoy_growth:
    print(f"   • YoY Growth: {yoy_growth:.2f}%")
print(f"   • Top Category: {category_revenue.index[0]}")
print(f"   • Repeat Customer Revenue: {repeat_revenue_pct:.1f}%")
print(f"   • Avg CLV: ${avg_clv:,.2f}")
print(f"\n📁 Visualizations saved to: {viz_path}")

print("=" * 70)

