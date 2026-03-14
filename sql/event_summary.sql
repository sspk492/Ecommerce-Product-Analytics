SELECT
    event_type,
    COUNT(*) AS event_count
FROM ecommerce_events
GROUP BY event_type
ORDER BY event_count DESC;