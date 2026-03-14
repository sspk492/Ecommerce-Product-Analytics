SELECT
    category_code,
    COUNT(*) AS purchase_events,
    COUNT(DISTINCT user_id) AS unique_users,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(AVG(revenue), 2) AS avg_revenue_per_purchase
FROM ecommerce_events
WHERE event_type = 'purchase'
GROUP BY category_code
ORDER BY total_revenue DESC;