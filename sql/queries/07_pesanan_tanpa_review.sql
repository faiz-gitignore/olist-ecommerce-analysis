-- Pertanyaan: berapa pesanan yang belum punya review?
-- Catatan: LEFT JOIN mempertahankan semua pesanan; yang tidak menemukan pasangan
--          di reviews mendapat NULL. Gunakan IS NULL, bukan "= NULL".
SELECT COUNT(*) AS pesanan_tanpa_review
FROM orders o
LEFT JOIN reviews r ON r.order_id = o.order_id
WHERE r.order_id IS NULL;
