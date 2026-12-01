-- Mart: one row per day, dashboard-ready. Cluster by the date column the
-- dashboards filter on, and size the warehouse to the load, with
-- auto-suspend so an idle warehouse does not burn credits.
CREATE OR REPLACE TABLE mart_daily_revenue CLUSTER BY (order_date) AS
SELECT DATE(ordered_at) AS order_date, COUNT(*) AS order_count,
       SUM(total_amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1 ORDER BY 1;
