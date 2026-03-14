SELECT
SUM(is_view) AS views,
SUM(is_cart) AS carts,
SUM(is_purchase) AS purchases
FROM ecommerce_events;

SELECT
event_date,
COUNT(*) AS total_events,
COUNT(DISTINCT user_id) AS active_users,
SUM(revenue) AS total_revenue
FROM ecommerce_events
GROUP BY event_date
ORDER BY event_date;

SELECT
category_code,
COUNT(*) AS purchase_events,
SUM(revenue) AS total_revenue,
COUNT(DISTINCT user_id) AS unique_users
FROM ecommerce_events
WHERE event_type='purchase'
GROUP BY category_code
ORDER BY total_revenue DESC;

SELECT
brand,
COUNT(*) AS purchases,
SUM(revenue) AS revenue
FROM ecommerce_events
WHERE event_type='purchase'
GROUP BY brand
ORDER BY revenue DESC;