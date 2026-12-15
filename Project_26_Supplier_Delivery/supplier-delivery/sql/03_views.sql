-- Keep orders without a shipment. Count each order only once.
CREATE OR REPLACE VIEW order_receipts AS
SELECT p.po_id, p.supplier_id, p.due_date, p.ordered_qty,
       SUM(CASE WHEN s.received_date <= p.due_date THEN s.qty ELSE 0 END) AS by_due
FROM purchase_orders p LEFT JOIN shipments s ON p.po_id = s.po_id
GROUP BY p.po_id, p.supplier_id, p.due_date, p.ordered_qty;

CREATE OR REPLACE VIEW supplier_scores AS
SELECT s.supplier, COUNT(*) AS order_count,
       SUM(CASE WHEN r.by_due > 0 THEN 1 ELSE 0 END) AS on_time_count,
       SUM(CASE WHEN r.by_due >= r.ordered_qty THEN 1 ELSE 0 END) AS otif_count
FROM suppliers s JOIN order_receipts r ON s.supplier_id = r.supplier_id
GROUP BY s.supplier;
