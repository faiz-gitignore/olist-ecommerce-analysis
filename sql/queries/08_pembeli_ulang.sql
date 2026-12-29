-- Pertanyaan: berapa persen pelanggan yang membeli lebih dari sekali?
-- Catatan: pelanggan dikenali lewat customer_unique_id, karena customer_id berganti
--          pada setiap pesanan. Lapis pertama menghitung pesanan per orang,
--          lapis kedua menghitung berapa orang yang punya >= 2 pesanan.
WITH per_pelanggan AS (
    SELECT cu.customer_unique_id,
           COUNT(DISTINCT o.order_id) AS jumlah_pesanan
    FROM customers cu
    JOIN orders o ON o.customer_id = cu.customer_id
    GROUP BY cu.customer_unique_id
)
SELECT COUNT(*)                                       AS pelanggan,
       SUM(jumlah_pesanan >= 2)                       AS pembeli_ulang,
       ROUND(100.0 * AVG(jumlah_pesanan >= 2), 1)     AS persen_ulang
FROM per_pelanggan;
