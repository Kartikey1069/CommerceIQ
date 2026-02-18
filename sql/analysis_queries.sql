-- =====================================================
-- E-Commerce Analytics SQL Queries (SQLite Compatible)
-- =====================================================

-- =====================================================
-- 1. REVENUE ANALYSIS
-- =====================================================

SELECT 
    year,
    COUNT(*) AS transactions,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(AVG(revenue), 2) AS avg_transaction_value
FROM transactions
GROUP BY year
ORDER BY year;

-- =====================================================
-- 2. CATEGORY PERFORMANCE
-- =====================================================

SELECT 
    category,
    COUNT(*) AS transactions,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(
        SUM(revenue) * 100.0 /
        (SELECT SUM(revenue) FROM transactions),
        2
    ) AS revenue_percentage
FROM transactions
GROUP BY category
ORDER BY total_revenue DESC;

-- =====================================================
-- 3. CUSTOMER SEGMENTATION
-- =====================================================

SELECT 
    customer_segment,
    COUNT(*) AS customer_count,
    ROUND(SUM(total_revenue), 2) AS segment_revenue,
    ROUND(AVG(total_revenue), 2) AS avg_clv
FROM (
    SELECT 
        customer_id,
        COUNT(*) AS purchase_count,
        SUM(revenue) AS total_revenue,
        CASE 
            WHEN COUNT(*) = 1 THEN 'One-time'
            WHEN COUNT(*) BETWEEN 2 AND 4 THEN 'Occasional'
            WHEN COUNT(*) BETWEEN 5 AND 10 THEN 'Regular'
            ELSE 'VIP'
        END AS customer_segment
    FROM transactions
    GROUP BY customer_id
)
GROUP BY customer_segment
ORDER BY segment_revenue DESC;

-- =====================================================
-- 4. REPEAT CUSTOMER SUMMARY (FIXED)
-- =====================================================

SELECT 'Total Customers' AS metric,
       COUNT(DISTINCT customer_id) AS value
FROM transactions

UNION ALL

SELECT 'Repeat Customers',
       COUNT(*) 
FROM (
    SELECT customer_id
    FROM transactions
    GROUP BY customer_id
    HAVING COUNT(*) > 1
)

UNION ALL

SELECT 'One-time Customers',
       COUNT(*)
FROM (
    SELECT customer_id
    FROM transactions
    GROUP BY customer_id
    HAVING COUNT(*) = 1
);

-- =====================================================
-- 5. GEOGRAPHIC ANALYSIS
-- =====================================================

SELECT 
    country,
    COUNT(*) AS transactions,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(
        SUM(revenue) * 100.0 /
        (SELECT SUM(revenue) FROM transactions),
        2
    ) AS revenue_percentage
FROM transactions
GROUP BY country
ORDER BY total_revenue DESC;

-- =====================================================
-- 6. DISCOUNT IMPACT
-- =====================================================

SELECT 
    CASE 
        WHEN discount = 0 THEN 'No Discount'
        WHEN discount <= 0.05 THEN '1-5%'
        WHEN discount <= 0.10 THEN '6-10%'
        WHEN discount <= 0.15 THEN '11-15%'
        ELSE '16%+'
    END AS discount_range,
    COUNT(*) AS transactions,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM transactions
GROUP BY discount_range
ORDER BY total_revenue DESC;

-- =====================================================
-- 7. CUSTOMER ACQUISITION COHORT (FIXED)
-- =====================================================

SELECT 
    cohort_month,
    COUNT(*) AS new_customers
FROM (
    SELECT 
        customer_id,
        strftime('%Y-%m', MIN(transaction_date)) AS cohort_month
    FROM transactions
    GROUP BY customer_id
)
GROUP BY cohort_month
ORDER BY cohort_month;

-- =====================================================
-- 8. CLV DISTRIBUTION
-- =====================================================

SELECT 
    clv_range,
    COUNT(*) AS customer_count,
    ROUND(SUM(clv), 2) AS total_revenue
FROM (
    SELECT 
        customer_id,
        SUM(revenue) AS clv,
        CASE 
            WHEN SUM(revenue) < 100 THEN '$0-99'
            WHEN SUM(revenue) < 200 THEN '$100-199'
            WHEN SUM(revenue) < 500 THEN '$200-499'
            WHEN SUM(revenue) < 1000 THEN '$500-999'
            ELSE '$1000+'
        END AS clv_range
    FROM transactions
    GROUP BY customer_id
)
GROUP BY clv_range
ORDER BY customer_count DESC;

-- =====================================================
-- 9. TOP 10% HIGH-VALUE CUSTOMERS (SQLite Version)
-- =====================================================

WITH customer_clv AS (
    SELECT 
        customer_id,
        SUM(revenue) AS lifetime_value,
        COUNT(*) AS total_purchases
    FROM transactions
    GROUP BY customer_id
),
ranked_customers AS (
    SELECT *,
           NTILE(10) OVER (ORDER BY lifetime_value DESC) AS decile
    FROM customer_clv
)
SELECT 
    customer_id,
    lifetime_value,
    total_purchases,
    ROUND(lifetime_value / total_purchases, 2) AS avg_order_value
FROM ranked_customers
WHERE decile = 1
ORDER BY lifetime_value DESC;

