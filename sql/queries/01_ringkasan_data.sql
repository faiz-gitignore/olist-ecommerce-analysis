-- Pertanyaan: seberapa besar data ini? (pemeriksaan awal)
-- Catatan: satu pelanggan bisa punya banyak customer_id (satu per pesanan),
--          jadi pelanggan dihitung dari customer_unique_id.
-- Pendapatan = jumlah harga barang, tanpa ongkos kirim.
SELECT
    (SELECT COUNT(*) FROM orders)                              AS pesanan,
    (SELECT COUNT(DISTINCT customer_unique_id) FROM customers) AS pelanggan_unik,
    (SELECT COUNT(*) FROM order_items)                         AS barang_terjual,
    (SELECT ROUND(SUM(price)) FROM order_items)                AS pendapatan_brl;
