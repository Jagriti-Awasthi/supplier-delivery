SELECT DENSE_RANK() OVER (ORDER BY 1.0 * otif_count / order_count DESC) AS supplier_rank,
       supplier, order_count, ROUND(100.0 * on_time_count / order_count, 1) AS on_time_pct,
       ROUND(100.0 * otif_count / order_count, 1) AS otif_pct
FROM supplier_scores
ORDER BY supplier_rank, supplier;

-- Partial orders at the deadline
SELECT po_id, due_date, ordered_qty, by_due, ordered_qty - by_due AS short_qty
FROM order_receipts
WHERE by_due > 0 AND by_due < ordered_qty
ORDER BY due_date;
