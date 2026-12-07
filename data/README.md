# Data

Dataset: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle, lisensi CC BY-NC-SA 4.0).

File CSV **tidak disimpan di repo ini** karena ukurannya ~126 MB. Notebook mengunduhnya otomatis lewat `kagglehub`. Kalau ingin menjalankan secara lokal, taruh 9 file CSV di folder ini.

## Skema relasi

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : "customer_id"
    ORDERS ||--o{ ORDER_ITEMS : "order_id"
    ORDERS ||--o{ ORDER_PAYMENTS : "order_id"
    ORDERS ||--o{ ORDER_REVIEWS : "order_id"
    PRODUCTS ||--o{ ORDER_ITEMS : "product_id"
    SELLERS ||--o{ ORDER_ITEMS : "seller_id"
    CATEGORY_TRANSLATION ||--o{ PRODUCTS : "product_category_name"
    GEOLOCATION }o--o{ CUSTOMERS : "zip_code_prefix"
    GEOLOCATION }o--o{ SELLERS : "zip_code_prefix"
```

| Tabel | Baris | Satu baris = | Key utama |
|---|---:|---|---|
| orders | 99.441 | satu pesanan | `order_id` |
| customers | 99.441 | satu pelanggan *per pesanan* | `customer_id` (lihat catatan) |
| order_items | 112.650 | satu barang dalam pesanan | `order_id` + `order_item_id` |
| order_payments | 103.886 | satu transaksi pembayaran | `order_id` + `payment_sequential` |
| order_reviews | 99.224 | satu review | `review_id` |
| products | 32.951 | satu produk | `product_id` |
| sellers | 3.095 | satu penjual | `seller_id` |
| geolocation | 1.000.163 | satu titik koordinat | (tidak unik) |
| category_translation | 71 | satu kategori | `product_category_name` |

**Catatan penting:** `customer_id` dibuat baru untuk setiap pesanan. Untuk mengenali orang yang sama lintas pesanan, gunakan `customer_unique_id`.
