WITH user_first_activity AS (
    SELECT
        user_id,
        MIN(DATE(event_time)) AS cohort_date
    FROM ecommerce_events
    GROUP BY user_id
),
user_activity AS (
    SELECT
        e.user_id,
        ufa.cohort_date,
        DATE(e.event_time) AS activity_date,
        DATEDIFF(DATE(e.event_time), ufa.cohort_date) AS days_since_first
    FROM ecommerce_events e
    JOIN user_first_activity ufa
        ON e.user_id = ufa.user_id
),
cohort_counts AS (
    SELECT
        cohort_date,
        days_since_first,
        COUNT(DISTINCT user_id) AS active_users
    FROM user_activity
    GROUP BY cohort_date, days_since_first
),
cohort_sizes AS (
    SELECT
        cohort_date,
        COUNT(DISTINCT user_id) AS cohort_size
    FROM user_first_activity
    GROUP BY cohort_date
)
SELECT
    cc.cohort_date,
    cc.days_since_first,
    cc.active_users,
    cs.cohort_size,
    ROUND(cc.active_users * 100.0 / cs.cohort_size, 2) AS retention_rate_pct
FROM cohort_counts cc
JOIN cohort_sizes cs
    ON cc.cohort_date = cs.cohort_date
ORDER BY cc.cohort_date, cc.days_since_first;