-- Pertanyaan: kategori produk mana yang menghasilkan pendapatan terbesar?
-- Catatan: GROUP BY wajib untuk setiap kolom non-agregat di SELECT.
--          Kategori 'unknown' (produk tanpa kategori) ikut terhitung di sini.
SELECT category,
       ROUND(SUM(price)) AS pendapatan
FROM order_items
GROUP BY category
ORDER BY pendapatan DESC
LIMIT 10;
