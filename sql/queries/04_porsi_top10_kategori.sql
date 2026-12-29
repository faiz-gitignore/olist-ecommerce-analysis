-- Pertanyaan: berapa persen pendapatan yang berasal dari 10 kategori teratas?
-- Catatan: pembagi memakai SELURUH pendapatan, termasuk kategori 'unknown',
--          karena itu tetap uang yang masuk. Jika 'unknown' dikeluarkan dari
--          pembagi, hasilnya menjadi 63,3% (bukan 62,5%).
WITH per_kategori AS (
    SELECT category, SUM(price) AS pendapatan
    FROM order_items
    WHERE category <> 'unknown'
    GROUP BY category
),
top10 AS (
    SELECT * FROM per_kategori
    ORDER BY pendapatan DESC
    LIMIT 10
)
SELECT ROUND(100.0 * (SELECT SUM(pendapatan) FROM top10)
                   / (SELECT SUM(price) FROM order_items), 1) AS persen_top10;
