-- Incremental merge: upsert on the business key, never a full reload.
MERGE INTO orders AS target
USING stg_orders AS source ON target.order_id = source.order_id
WHEN MATCHED THEN UPDATE SET customer_id = source.customer_id, status = source.status,
    total_amount = source.total_amount, ordered_at = source.ordered_at
WHEN NOT MATCHED THEN INSERT (order_id, customer_id, status, total_amount, ordered_at)
    VALUES (source.order_id, source.customer_id, source.status, source.total_amount, source.ordered_at);
