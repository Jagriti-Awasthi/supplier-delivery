CREATE TABLE suppliers (
    supplier_id NUMBER(4) PRIMARY KEY,
    supplier VARCHAR2(60) UNIQUE NOT NULL
);

CREATE TABLE purchase_orders (
    po_id VARCHAR2(12) PRIMARY KEY,
    supplier_id NUMBER(4) NOT NULL REFERENCES suppliers(supplier_id),
    due_date DATE NOT NULL,
    ordered_qty NUMBER(8) NOT NULL CHECK (ordered_qty > 0)
);

CREATE TABLE shipments (
    shipment_id NUMBER(8) PRIMARY KEY,
    po_id VARCHAR2(12) NOT NULL REFERENCES purchase_orders(po_id),
    received_date DATE,
    qty NUMBER(8) NOT NULL CHECK (qty > 0)
);
