-- Pertanyaan: negara bagian mana yang pesanannya paling sering terlambat?
-- Catatan: dibandingkan memakai PERSENTASE, bukan jumlah. SP punya pesanan terlambat
--          terbanyak hanya karena pesanannya paling banyak; persentasenya justru rendah.
--          HAVING membuang negara bagian kecil (< 1000 pesanan) karena persentasenya
--          tidak stabil. Hasil bergantung pada batas ini: dengan batas 100, urutan
--          teratas menjadi AL, MA, SE.
SELECT cu.state,
       COUNT(*)                          AS pesanan,
       SUM(o.is_late)                    AS terlambat,
       ROUND(100.0 * AVG(o.is_late), 1)  AS persen_terlambat
FROM orders o
JOIN customers cu ON cu.customer_id = o.customer_id
GROUP BY cu.state
HAVING COUNT(*) >= 1000
ORDER BY persen_terlambat DESC;
