# Dashboard Tableau

[Buka dashboard di Tableau Public](https://public.tableau.com/app/profile/faiz.aqila4547/viz/OlistE-commerceDashboard_17972390456650/Penjualan)

Ditujukan untuk manajer penjualan.

| Halaman | Isi | Interaksi |
|---|---|---|
| Penjualan | Pendapatan, jumlah pesanan, % terlambat, % kecewa, tren bulanan, top 10 kategori, top 10 negara bagian | Filter kategori dan tanggal |
| Kepuasan | Distribusi skor review, % kecewa menurut ketepatan dan lama pengiriman | Filter kategori dan tanggal |
| Segmen Pelanggan | Porsi pelanggan vs pendapatan per segmen RFM, tindakan per segmen | Sorot segmen |

## Menyiapkan data

1. Jalankan notebook `01_data_cleaning.ipynb` sehingga `data/clean/` terisi.
2. Dari folder repositori, jalankan `python dashboard/prepare_dashboard_data.py`.

Hasilnya ada di `dashboard/data/` (tidak di-upload): `olist_dashboard.xlsx` (lembar `orders` dan `items`, dihubungkan lewat `order_id`) dan `olist_rfm.xlsx` (sumber data terpisah untuk halaman segmen).

## Cara membaca angka

- **% terlambat 6,8%** dihitung dari semua pesanan. Angka **6,7%** pada halaman Kepuasan hanya dari pesanan yang punya review.
- Pendapatan adalah jumlah `price` per barang (tanpa ongkos kirim), sehingga filter kategori menghitung barang dari kategori itu saja.
- Halaman segmen memakai sorotan, bukan filter, karena filter akan mengubah pembagi persentase menjadi 100%.
- Teks kesimpulan di dashboard ditulis manual untuk keseluruhan data dan tidak berubah saat difilter.

Sumber data: Brazilian E-Commerce Public Dataset by Olist (Kaggle), lisensi CC BY-NC-SA 4.0.
