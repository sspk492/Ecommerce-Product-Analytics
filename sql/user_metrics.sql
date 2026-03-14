SELECT
    user_id,
    MIN(event_time) AS first_event_time,
    MAX(event_time) AS last_event_time,
    COUNT(*) AS total_events,
    COUNT(DISTINCT user_session) AS total_sessions,
    SUM(CASE WHEN event_type = 'view' THEN 1 ELSE 0 END) AS total_views,
    SUM(CASE WHEN event_type = 'cart' THEN 1 ELSE 0 END) AS total_carts,
    SUM(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) AS total_purchases,
    ROUND(SUM(revenue), 2) AS total_revenue,
    DATEDIFF(MAX(event_time), MIN(event_time)) AS active_days,
    CASE
        WHEN SUM(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) > 0 THEN 1
        ELSE 0
    END AS converted,
    ROUND(
        SUM(revenue) / NULLIF(SUM(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END), 0),
        2
    ) AS avg_revenue_per_purchase
FROM ecommerce_events
GROUP BY user_id;