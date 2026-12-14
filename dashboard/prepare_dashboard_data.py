"""Bangun tabel untuk dashboard Tableau dari data/clean/.

Jalankan dari folder repositori:  python dashboard/prepare_dashboard_data.py
Hasil di dashboard/data/: orders_dashboard.csv, items_dashboard.csv, rfm_customers.csv,
serta olist_dashboard.xlsx dan olist_rfm.xlsx (jika openpyxl terpasang).
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CLEAN = ROOT / "data" / "clean"
OUT = Path(__file__).resolve().parent / "data"
OUT.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(
    CLEAN / "orders_clean.csv",
    parse_dates=["order_purchase_timestamp"],
    usecols=["order_id", "customer_id", "order_purchase_timestamp",
             "delivery_days", "delay_days", "is_late"],
)
items = pd.read_csv(CLEAN / "items_clean.csv",
                    usecols=["order_id", "order_item_id", "price", "freight_value", "category"])
customers = pd.read_csv(CLEAN / "customers_clean.csv",
                        usecols=["customer_id", "customer_unique_id", "customer_state"])
reviews = pd.read_csv(CLEAN / "reviews_clean.csv", usecols=["order_id", "review_score"])

orders["order_date"] = orders["order_purchase_timestamp"].dt.normalize()
orders["purchase_month"] = orders["order_date"].dt.to_period("M").dt.to_timestamp()
orders["is_late"] = orders["is_late"].astype(int)
orders = orders.merge(customers[["customer_id", "customer_state"]], on="customer_id")

# Item table: satu baris per barang (dipakai untuk pendapatan per kategori)
items_dash = items[items["order_id"].isin(orders["order_id"])]

# Order table: satu baris per pesanan (hanya pesanan yang punya barang)
agg = items.groupby("order_id").agg(
    revenue=("price", "sum"), freight=("freight_value", "sum"), items=("order_item_id", "count"))
main_cat = (items.sort_values(["order_id", "price"], ascending=[True, False])
                 .drop_duplicates("order_id")[["order_id", "category"]]
                 .rename(columns={"category": "main_category"}))
orders_dash = (orders.merge(agg, on="order_id", how="inner")
                     .merge(main_cat, on="order_id", how="left")
                     .merge(reviews, on="order_id", how="left"))
orders_dash["has_review"] = orders_dash["review_score"].notna().astype(int)
orders_dash["is_unhappy"] = np.where(orders_dash["review_score"].isna(), np.nan,
                                     (orders_dash["review_score"] <= 2).astype(float))
orders_dash["is_satisfied"] = np.where(orders_dash["review_score"].isna(), np.nan,
                                       (orders_dash["review_score"] >= 4).astype(float))
orders_dash = orders_dash[[
    "order_id", "order_date", "purchase_month", "customer_state", "main_category",
    "revenue", "freight", "items", "delivery_days", "delay_days", "is_late",
    "review_score", "has_review", "is_unhappy", "is_satisfied"]]

# RFM table: logika sama dengan notebook 04
order_value = items.groupby("order_id")["price"].sum().reset_index()
base = (orders.merge(customers[["customer_id", "customer_unique_id"]], on="customer_id")
              .merge(order_value, on="order_id", how="inner"))
snapshot = base["order_purchase_timestamp"].max() + pd.Timedelta(days=1)
last_state = (base.sort_values("order_purchase_timestamp")
                  .drop_duplicates("customer_unique_id", keep="last")
                  [["customer_unique_id", "customer_state"]])
rfm = base.groupby("customer_unique_id").agg(
    last_purchase=("order_purchase_timestamp", "max"),
    frequency=("order_id", "nunique"),
    monetary=("price", "sum"),
).reset_index()
rfm["recency"] = (snapshot - rfm["last_purchase"]).dt.days
rfm["last_purchase"] = rfm["last_purchase"].dt.normalize()
rfm["r_score"] = pd.qcut(rfm["recency"], 5, labels=[5, 4, 3, 2, 1]).astype(int)
rfm["m_score"] = pd.qcut(rfm["monetary"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["f_group"] = np.where(rfm["frequency"] >= 2, "repeat", "one-time")
conditions = [
    (rfm["f_group"] == "repeat") & (rfm["r_score"] >= 3),
    (rfm["r_score"] >= 4) & (rfm["m_score"] >= 4),
    (rfm["r_score"] >= 4) & (rfm["m_score"] <= 3),
    (rfm["r_score"] <= 2) & (rfm["m_score"] >= 4),
    (rfm["r_score"] <= 2) & (rfm["m_score"] <= 3),
]
names = ["Loyal repeat", "Champions", "New / small", "Can't lose", "Lost / low value"]
rfm["segment"] = np.select(conditions, names, default="Need attention")
rfm = rfm.merge(last_state, on="customer_unique_id", how="left")

orders_dash.to_csv(OUT / "orders_dashboard.csv", index=False, date_format="%Y-%m-%d")
items_dash.to_csv(OUT / "items_dashboard.csv", index=False, date_format="%Y-%m-%d")
rfm.to_csv(OUT / "rfm_customers.csv", index=False, date_format="%Y-%m-%d")

# Versi Excel: Tableau tidak perlu menebak pemisah kolom
try:
    import openpyxl  # noqa: F401
except ImportError:
    print("openpyxl tidak terpasang: file Excel dilewati")
else:
    def as_dates(table):
        date_cols = [c for c in table.columns if pd.api.types.is_datetime64_any_dtype(table[c])]
        return table.assign(**{c: table[c].dt.date for c in date_cols})

    for old in OUT.glob("*.xlsx"):
        old.unlink()
    with pd.ExcelWriter(OUT / "olist_dashboard.xlsx") as writer:
        as_dates(orders_dash).to_excel(writer, sheet_name="orders", index=False)
        as_dates(items_dash).to_excel(writer, sheet_name="items", index=False)
    as_dates(rfm).to_excel(OUT / "olist_rfm.xlsx", sheet_name="rfm", index=False)

print(f"orders_dashboard : {len(orders_dash):,} rows")
print(f"items_dashboard  : {len(items_dash):,} rows")
print(f"rfm_customers    : {len(rfm):,} rows")
