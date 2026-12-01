-- Staging: rename and cast only, no business logic (Snowflake dialect).
CREATE OR REPLACE TABLE stg_orders AS
SELECT order_id::NUMBER AS order_id, customer_id::NUMBER AS customer_id,
       status::VARCHAR AS status, total_amount::NUMBER(12,2) AS total_amount,
       ordered_at::TIMESTAMP_NTZ AS ordered_at
FROM raw_orders;
