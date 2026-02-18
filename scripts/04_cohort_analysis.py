"""
E-Commerce Cohort Analysis
Analyzes customer retention patterns and cohort behavior
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")

print("=" * 70)
print("E-COMMERCE COHORT ANALYSIS")
print("=" * 70)

# ==============================
# Setup Paths
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent
input_path = BASE_DIR / "data" / "cleaned_ecommerce_data.csv"
viz_path = BASE_DIR / "visualizations"
data_path = BASE_DIR / "data"

viz_path.mkdir(exist_ok=True)

# ==============================
# Load Data
# ==============================

print("\n📂 Loading cleaned data...")
df = pd.read_csv(input_path)
df["transaction_date"] = pd.to_datetime(df["transaction_date"])
print(f"   ✓ Loaded {len(df):,} records")

# ==============================
# 1. PREPARE COHORT DATA
# ==============================

print("\n" + "=" * 70)
print("1️⃣  PREPARING COHORT DATA")
print("=" * 70)

customer_first_purchase = (
    df.groupby("customer_id")["transaction_date"]
    .min()
    .reset_index()
)

customer_first_purchase.columns = ["customer_id", "cohort_date"]
customer_first_purchase["cohort_month"] = (
    customer_first_purchase["cohort_date"].dt.to_period("M")
)

df = df.merge(
    customer_first_purchase[["customer_id", "cohort_month"]],
    on="customer_id",
    how="left",
)

df["transaction_month"] = df["transaction_date"].dt.to_period("M")
df["months_since_first_purchase"] = (
    df["transaction_month"] - df["cohort_month"]
).apply(lambda x: x.n)

print("✓ Cohort preparation complete")

# ==============================
# 2. COHORT RETENTION MATRIX
# ==============================

cohort_data = (
    df.groupby(["cohort_month", "months_since_first_purchase"])
    .agg(customers=("customer_id", "nunique"),
         revenue=("revenue", "sum"))
    .reset_index()
)

retention_matrix = cohort_data.pivot(
    index="cohort_month",
    columns="months_since_first_purchase",
    values="customers"
)

cohort_size = retention_matrix.iloc[:, 0]
retention_pct = retention_matrix.divide(cohort_size, axis=0) * 100

avg_retention = retention_pct.mean()

print("\n📈 Sample Retention Matrix (first 5 cohorts, 12 months):")
print(retention_pct.iloc[:5, :12].round(1))

# ==============================
# 3. REPEAT & LOYAL ANALYSIS
# ==============================

purchases_per_customer = df.groupby("customer_id")["transaction_id"].count()

one_time = (purchases_per_customer == 1).sum()
repeat = (purchases_per_customer > 1).sum()
loyal = (purchases_per_customer >= 5).sum()

total_customers = len(purchases_per_customer)
total_revenue = df["revenue"].sum()

repeat_ids = purchases_per_customer[purchases_per_customer > 1].index
loyal_ids = purchases_per_customer[purchases_per_customer >= 5].index

repeat_revenue = df[df["customer_id"].isin(repeat_ids)]["revenue"].sum()
loyal_revenue = df[df["customer_id"].isin(loyal_ids)]["revenue"].sum()

print("\n👥 Customer Segmentation:")
print(f"   • One-time: {one_time:,} ({one_time/total_customers*100:.1f}%)")
print(f"   • Repeat: {repeat:,} ({repeat/total_customers*100:.1f}%)")
print(f"   • Loyal (5+): {loyal:,} ({loyal/total_customers*100:.1f}%)")

# ==============================
# 4. VISUALIZATIONS
# ==============================

print("\n📊 Creating visualizations...")

# Heatmap
plt.figure(figsize=(16, 10))
sns.heatmap(
    retention_pct.iloc[:, :12],
    annot=True,
    fmt=".0f",
    cmap="RdYlGn",
    vmin=0,
    vmax=100
)
plt.title("Customer Retention Cohort Analysis (%)")
plt.tight_layout()
plt.savefig(viz_path / "08_cohort_retention_heatmap.png", dpi=300)
plt.close()

# Retention curve
plt.figure(figsize=(12, 6))
months_to_plot = min(24, len(avg_retention))
plt.plot(range(months_to_plot),
         avg_retention.iloc[:months_to_plot],
         marker="o")
plt.title("Average Customer Retention Over Time")
plt.xlabel("Months Since First Purchase")
plt.ylabel("Retention %")
plt.tight_layout()
plt.savefig(viz_path / "09_retention_curve.png", dpi=300)
plt.close()

# Purchase frequency
plt.figure(figsize=(12, 6))
purchase_freq = purchases_per_customer.value_counts().sort_index()
plt.bar(purchase_freq.index[:20],
        purchase_freq.values[:20])
plt.title("Purchase Frequency Distribution")
plt.xlabel("Number of Purchases")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig(viz_path / "10_purchase_frequency.png", dpi=300)
plt.close()

# ==============================
# 5. EXPORT FOR DASHBOARDS
# ==============================

retention_pct.reset_index().to_csv(
    data_path / "cohort_retention_data.csv",
    index=False
)

customer_segment_export = pd.DataFrame({
    "customer_id": purchases_per_customer.index,
    "total_purchases": purchases_per_customer.values
})

customer_segment_export["segment"] = customer_segment_export[
    "total_purchases"
].apply(lambda x: "Loyal (5+)" if x >= 5
        else ("Repeat" if x > 1 else "One-time"))

customer_revenue = df.groupby("customer_id")["revenue"].sum().reset_index()

customer_segment_export = customer_segment_export.merge(
    customer_revenue,
    on="customer_id",
    how="left"
)

customer_segment_export.to_csv(
    data_path / "customer_segments_data.csv",
    index=False
)

print("✓ Cohort data exported for dashboards")

# ==============================
# FINAL SUMMARY
# ==============================

print("\n" + "=" * 70)
print("✅ COHORT ANALYSIS COMPLETE")
print("=" * 70)

print(f"\n📊 Key Insights:")
print(f"   • Total Cohorts: {len(retention_matrix)}")

if len(avg_retention) > 1:
    print(f"   • Avg Month 1 Retention: {avg_retention.iloc[1]:.1f}%")
if len(avg_retention) > 6:
    print(f"   • Avg Month 6 Retention: {avg_retention.iloc[6]:.1f}%")
if len(avg_retention) > 12:
    print(f"   • Avg Month 12 Retention: {avg_retention.iloc[12]:.1f}%")

print(f"   • Repeat Customer Rate: {repeat/total_customers*100:.1f}%")
print(f"   • Repeat Revenue Share: {repeat_revenue/total_revenue*100:.1f}%")
print(f"   • Loyal Revenue Share: {loyal_revenue/total_revenue*100:.1f}%")

print("\n📁 Visualizations saved in:", viz_path)
print("=" * 70)

