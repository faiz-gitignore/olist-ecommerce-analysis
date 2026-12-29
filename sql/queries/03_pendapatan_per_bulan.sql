-- Pertanyaan: bagaimana tren pendapatan dan jumlah pesanan tiap bulan?
-- Catatan: JOIN ke order_items menggandakan pesanan yang berisi beberapa barang,
--          maka jumlah pesanan memakai COUNT(DISTINCT order_id), bukan COUNT(*).
SELECT o.purchase_month,
       ROUND(SUM(i.price))        AS pendapatan,
       COUNT(DISTINCT o.order_id) AS pesanan
FROM orders o
JOIN order_items i ON i.order_id = o.order_id
GROUP BY o.purchase_month
ORDER BY o.purchase_month;
