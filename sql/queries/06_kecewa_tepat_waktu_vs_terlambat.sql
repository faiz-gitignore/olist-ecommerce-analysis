-- Pertanyaan: apakah pesanan terlambat lebih sering membuat pelanggan kecewa?
-- Definisi: kecewa = skor review 1-2. AVG dari kondisi 1/0 = proporsi.
-- Catatan: JOIN biasa (INNER) hanya memuat pesanan yang punya review.
--          Ini hubungan, bukan bukti sebab-akibat.
SELECT o.is_late,
       COUNT(*)                                        AS pesanan_ber_review,
       ROUND(100.0 * AVG(r.review_score <= 2), 1)      AS persen_kecewa
FROM orders o
JOIN reviews r ON r.order_id = o.order_id
GROUP BY o.is_late;
