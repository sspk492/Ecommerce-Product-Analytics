CREATE DATABASE IF NOT EXISTS product_growth_analytics;
USE product_growth_analytics;

DROP TABLE IF EXISTS ecommerce_events;

CREATE TABLE ecommerce_events (
    event_time DATETIME,
    event_type VARCHAR(20),
    product_id BIGINT,
    category_id BIGINT,
    category_code VARCHAR(255),
    brand VARCHAR(100),
    price DECIMAL(10,2),
    user_id BIGINT,
    user_session VARCHAR(100),
    event_date DATE,
    event_month VARCHAR(10),
    event_hour INT,
    day_of_week VARCHAR(20),
    is_view INT,
    is_cart INT,
    is_purchase INT,
    revenue DECIMAL(10,2),
    first_event_time DATETIME,
    cohort_month VARCHAR(10)
);





