"""
E-Commerce Sales Data Generator
Generates 50,000+ transaction records with realistic patterns
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from pathlib import Path

# ==============================
# Configuration
# ==============================

np.random.seed(42)
random.seed(42)

NUM_TRANSACTIONS = 52000
NUM_CUSTOMERS = 8000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

print("=" * 70)
print("E-COMMERCE DATA GENERATION SCRIPT")
print("=" * 70)

# ==============================
# Product Catalog
# ==============================

products = {
    'Electronics': [
        ('Wireless Mouse', 29.99),
        ('USB-C Cable', 12.99),
        ('Laptop Stand', 45.99),
        ('Bluetooth Headphones', 89.99),
        ('Webcam HD', 69.99),
        ('Mechanical Keyboard', 119.99),
        ('Phone Case', 19.99),
        ('Power Bank', 34.99),
        ('Wireless Charger', 24.99),
        ('Screen Protector', 9.99),
    ],
    'Home & Kitchen': [
        ('Coffee Maker', 79.99),
        ('Blender', 59.99),
        ('Cookware Set', 149.99),
        ('Air Fryer', 129.99),
        ('Vacuum Cleaner', 199.99),
        ('Dish Rack', 24.99),
        ('Cutting Board', 18.99),
        ('Storage Containers', 29.99),
        ('Toaster', 39.99),
        ('Mixing Bowls', 34.99),
    ],
    'Sports & Outdoors': [
        ('Yoga Mat', 34.99),
        ('Resistance Bands', 24.99),
        ('Water Bottle', 15.99),
        ('Camping Tent', 199.99),
        ('Sleeping Bag', 89.99),
        ('Hiking Backpack', 79.99),
        ('Dumbbells Set', 119.99),
        ('Running Shoes', 89.99),
        ('Fitness Tracker', 149.99),
        ('Jump Rope', 12.99),
    ],
    'Books': [
        ('Fiction Novel', 14.99),
        ('Cookbook', 24.99),
        ('Self-Help Book', 19.99),
        ('Biography', 22.99),
        ('Technical Manual', 49.99),
        ('Art Book', 39.99),
        ('Children\'s Book', 12.99),
        ('Business Book', 29.99),
    ],
    'Clothing': [
        ('T-Shirt', 19.99),
        ('Jeans', 49.99),
        ('Sweater', 44.99),
        ('Jacket', 89.99),
        ('Sneakers', 69.99),
        ('Dress', 59.99),
        ('Hoodie', 39.99),
        ('Socks Pack', 14.99),
    ]
}

# Flatten products
all_products = []
for category, items in products.items():
    for name, price in items:
        all_products.append({
            "product_name": name,
            "category": category,
            "base_price": price
        })

print(f"\n📦 Product Catalog: {len(all_products)} products")

# ==============================
# Customer Generation
# ==============================

print(f"👥 Generating {NUM_CUSTOMERS:,} customers...")

customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, NUM_CUSTOMERS + 1)]

customer_segments = np.random.choice(
    ['One-time', 'Occasional', 'Regular', 'VIP'],
    size=NUM_CUSTOMERS,
    p=[0.40, 0.30, 0.20, 0.10]
)

customer_data = pd.DataFrame({
    "customer_id": customer_ids,
    "segment": customer_segments
})

segment_weight_map = {
    'VIP': 4,
    'Regular': 3,
    'Occasional': 2,
    'One-time': 1
}

weights = customer_data["segment"].map(segment_weight_map)

# ==============================
# Transaction Generation
# ==============================

print(f"💳 Generating {NUM_TRANSACTIONS:,} transactions...")

transactions = []
days_range = (END_DATE - START_DATE).days

for i in range(NUM_TRANSACTIONS):

    customer = customer_data.sample(1, weights=weights).iloc[0]
    product = random.choice(all_products)

    transaction_date = START_DATE + timedelta(days=random.randint(0, days_range))

    if customer['segment'] == 'VIP':
        quantity = np.random.choice([1, 2, 3, 4], p=[0.4, 0.3, 0.2, 0.1])
    elif customer['segment'] == 'Regular':
        quantity = np.random.choice([1, 2, 3], p=[0.6, 0.3, 0.1])
    else:
        quantity = np.random.choice([1, 2], p=[0.85, 0.15])

    discount = np.random.choice([0, 0.05, 0.10, 0.15, 0.20],
                                p=[0.6, 0.15, 0.15, 0.07, 0.03])

    unit_price = round(product["base_price"] * (1 - discount), 2)
    total_amount = round(unit_price * quantity, 2)

    payment_method = np.random.choice(
        ['Credit Card', 'Debit Card', 'PayPal', 'Gift Card'],
        p=[0.50, 0.25, 0.20, 0.05]
    )

    shipping_method = np.random.choice(
        ['Standard', 'Express', 'Next Day'],
        p=[0.70, 0.20, 0.10]
    )

    country = np.random.choice(
        ['USA', 'Canada', 'UK', 'Australia', 'Germany'],
        p=[0.70, 0.10, 0.08, 0.07, 0.05]
    )

    transactions.append({
        "transaction_id": f"TXN{str(i + 1).zfill(6)}",
        "customer_id": customer["customer_id"],
        "transaction_date": transaction_date,
        "product_name": product["product_name"],
        "category": product["category"],
        "quantity": quantity,
        "unit_price": unit_price,
        "discount": discount,
        "total_amount": total_amount,
        "payment_method": payment_method,
        "shipping_method": shipping_method,
        "country": country
    })

    if (i + 1) % 10000 == 0:
        print(f"   ✓ Generated {i + 1:,} transactions")

df = pd.DataFrame(transactions)

# ==============================
# Add Duplicates
# ==============================

print("\n🔄 Adding ~3,200 duplicate records...")
duplicate_indices = np.random.choice(df.index, size=3200, replace=False)
duplicates = df.loc[duplicate_indices]
df = pd.concat([df, duplicates], ignore_index=True)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# ==============================
# Introduce Missing Values (~12%)
# ==============================

print("❌ Introducing ~12% missing values...")

missing_rate = 0.12
nullable_columns = ['payment_method', 'shipping_method', 'country', 'discount']

for col in nullable_columns:
    mask = np.random.rand(len(df)) < missing_rate
    df.loc[mask, col] = np.nan

# ==============================
# Save File (Robust Path)
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent
output_path = BASE_DIR / "data" / "raw_ecommerce_data.csv"

print(f"\n💾 Saving raw data to: {output_path}")
df.to_csv(output_path, index=False)

# ==============================
# Summary
# ==============================

print("\n" + "=" * 70)
print("✅ DATA GENERATION COMPLETE")
print("=" * 70)

print(f"\n📊 Total records: {len(df):,}")
print(f"   Unique transactions: {df['transaction_id'].nunique():,}")
print(f"   Duplicate records: {len(df) - df['transaction_id'].nunique():,}")
print(f"   Unique customers: {df['customer_id'].nunique():,}")
print(f"   Total revenue: ${df['total_amount'].sum():,.2f}")

print("\n❌ Missing Values:")
for col in df.columns:
    missing = df[col].isnull().sum()
    if missing > 0:
        print(f"   {col}: {missing:,} ({(missing/len(df))*100:.1f}%)")

print("\n📦 Category Distribution:")
for cat, count in df['category'].value_counts().items():
    print(f"   {cat}: {count:,}")

print("\n✅ File saved successfully.")
print("=" * 70)

