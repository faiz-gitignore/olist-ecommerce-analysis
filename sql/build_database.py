"""Bangun database SQLite (sql/olist.db) dari data/clean/.

Jalankan dari folder repositori:  python sql/build_database.py
Hanya memakai pustaka bawaan Python (csv, sqlite3). Teks review sengaja tidak dimasukkan.
"""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLEAN = ROOT / "data" / "clean"
DB = Path(__file__).resolve().parent / "olist.db"

SCHEMA = """
CREATE TABLE customers (
    customer_id        TEXT PRIMARY KEY,
    customer_unique_id TEXT NOT NULL,
    zip_prefix         TEXT,
    city               TEXT,
    state              TEXT
);
CREATE TABLE orders (
    order_id           TEXT PRIMARY KEY,
    customer_id        TEXT NOT NULL REFERENCES customers(customer_id),
    order_status       TEXT,
    purchase_ts        TEXT,
    approved_at        TEXT,
    delivered_carrier  TEXT,
    delivered_customer TEXT,
    estimated_delivery TEXT,
    delivery_days      INTEGER,
    delay_days         INTEGER,
    is_late            INTEGER,
    purchase_month     TEXT
);
CREATE TABLE order_items (
    order_id      TEXT NOT NULL REFERENCES orders(order_id),
    order_item_id INTEGER NOT NULL,
    product_id    TEXT,
    seller_id     TEXT,
    shipping_limit_date TEXT,
    price         REAL,
    freight_value REAL,
    category      TEXT,
    PRIMARY KEY (order_id, order_item_id)
);
CREATE TABLE reviews (
    review_id    TEXT,
    order_id     TEXT NOT NULL REFERENCES orders(order_id),
    review_score INTEGER,
    created_at   TEXT,
    answered_at  TEXT
);
CREATE TABLE payments (
    order_id     TEXT NOT NULL REFERENCES orders(order_id),
    payment_sequential INTEGER NOT NULL,
    payment_type TEXT,
    installments INTEGER,
    payment_value REAL,
    PRIMARY KEY (order_id, payment_sequential)
);
CREATE TABLE products (
    product_id TEXT PRIMARY KEY,
    category   TEXT,
    photos_qty INTEGER,
    weight_g   REAL,
    length_cm  REAL,
    height_cm  REAL,
    width_cm   REAL
);
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_month    ON orders(purchase_month);
CREATE INDEX idx_items_product   ON order_items(product_id);
CREATE INDEX idx_reviews_order   ON reviews(order_id);
CREATE INDEX idx_customers_uid   ON customers(customer_unique_id);
"""


def text(v):
    return v if v != "" else None


def integer(v):
    return int(float(v)) if v != "" else None


def real(v):
    return float(v) if v != "" else None


def flag(v):
    return 1 if v.strip().lower() in ("true", "1", "1.0") else 0


# nama file -> (tabel, fungsi yang mengubah satu baris CSV menjadi satu baris tabel)
LOADERS = {
    "customers_clean.csv": ("customers", lambda r: (
        r["customer_id"], r["customer_unique_id"], text(r["customer_zip_code_prefix"]),
        text(r["customer_city"]), text(r["customer_state"]))),
    "orders_clean.csv": ("orders", lambda r: (
        r["order_id"], r["customer_id"], text(r["order_status"]),
        text(r["order_purchase_timestamp"]), text(r["order_approved_at"]),
        text(r["order_delivered_carrier_date"]), text(r["order_delivered_customer_date"]),
        text(r["order_estimated_delivery_date"]), integer(r["delivery_days"]),
        integer(r["delay_days"]), flag(r["is_late"]), text(r["purchase_month"]))),
    "items_clean.csv": ("order_items", lambda r: (
        r["order_id"], integer(r["order_item_id"]), text(r["product_id"]), text(r["seller_id"]),
        text(r["shipping_limit_date"]), real(r["price"]), real(r["freight_value"]),
        text(r["category"]))),
    "reviews_clean.csv": ("reviews", lambda r: (
        r["review_id"], r["order_id"], integer(r["review_score"]),
        text(r["review_creation_date"]), text(r["review_answer_timestamp"]))),
    "payments_clean.csv": ("payments", lambda r: (
        r["order_id"], integer(r["payment_sequential"]), text(r["payment_type"]),
        integer(r["payment_installments"]), real(r["payment_value"]))),
    "products_clean.csv": ("products", lambda r: (
        r["product_id"], text(r["category"]), integer(r["product_photos_qty"]),
        real(r["product_weight_g"]), real(r["product_length_cm"]),
        real(r["product_height_cm"]), real(r["product_width_cm"]))),
}

if DB.exists():
    DB.unlink()
con = sqlite3.connect(DB)
con.executescript(SCHEMA)

for filename, (table, convert) in LOADERS.items():
    with open(CLEAN / filename, encoding="utf-8", newline="") as fh:
        rows = [convert(r) for r in csv.DictReader(fh)]
    marks = ",".join("?" * len(rows[0]))
    con.executemany(f"INSERT INTO {table} VALUES ({marks})", rows)
    print(f"{table:12s}: {len(rows):>7,} baris")

con.commit()
con.close()
print(f"\nSelesai: {DB} ({DB.stat().st_size / 1e6:.1f} MB)")
