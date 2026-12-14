
-- 1. Total telecom records
SELECT COUNT(*) AS total_records
FROM telecom_records;

-- 2. Unique customers
SELECT COUNT(DISTINCT customer_id) AS total_customers
FROM telecom_records;

-- 3. Regional analytics
SELECT
    region,
    COUNT(*) AS total_records,
    ROUND(SUM(data_usage), 2) AS total_data_usage,
    ROUND(AVG(call_duration), 2) AS avg_call_duration
FROM telecom_records
GROUP BY region
ORDER BY total_data_usage DESC;

-- 4. Top 10 customers by data usage
SELECT
    customer_id,
    SUM(data_usage) AS total_usage
FROM telecom_records
GROUP BY customer_id
ORDER BY total_usage DESC
LIMIT 10;

-- 5. Overall telecom performance
SELECT
    ROUND(AVG(data_usage), 2) AS avg_data_usage,
    ROUND(AVG(call_duration), 2) AS avg_call_duration,
    SUM(sms_count) AS total_sms,
    SUM(call_duration) AS total_call_duration
FROM telecom_records;
