# Analisis SQL: Olist E-commerce

Temuan utama proyek ini diulang dengan **SQL (SQLite)** untuk memeriksa apakah angkanya sama dengan hasil Python dan Tableau. Hasilnya sama: pendapatan 13.179.778 BRL, 6,8% pesanan terlambat, 62,4% pelanggan kecewa pada pesanan terlambat vs 9,2% pada yang tepat waktu, dan 97,0% pelanggan hanya membeli sekali.

Setiap query ada di folder [`queries/`](queries/), lengkap dengan komentar tentang pertanyaan dan keputusan analisisnya.

## Database

Enam tabel hasil pembersihan di notebook 01, dimuat ke SQLite oleh [`build_database.py`](build_database.py): `orders`, `order_items`, `customers`, `reviews`, `payments`, `products`. Teks komentar review tidak dimasukkan.

Hubungan antar tabel:

- `orders.order_id` = `order_items.order_id` = `reviews.order_id` = `payments.order_id`
- `orders.customer_id` = `customers.customer_id`

## Hasil

| # | Pertanyaan | Hasil |
|---|---|---|
| 01 | Seberapa besar data ini? | 96.203 pesanan, 93.096 pelanggan unik, 109.872 barang, pendapatan 13.179.778 BRL |
| 02 | Kategori dengan pendapatan terbesar? | health_beauty (1,23 juta), watches_gifts (1,16 juta), bed_bath_table (1,02 juta) |
| 03 | Tren pendapatan bulanan? | 111.798 (Jan 2017), puncak 987.648 (Nov 2017), 838.577 (Agu 2018) |
| 04 | Porsi 10 kategori teratas? | 62,5% dari seluruh pendapatan |
| 05 | Negara bagian paling sering terlambat? | CE 13,8%, BA 12,2%, RJ 12,1%; SP hanya 4,5% |
| 06 | Terlambat vs kecewa? | 9,2% kecewa (tepat waktu) vs 62,4% (terlambat) |
| 07 | Pesanan tanpa review? | 643 pesanan |
| 08 | Pembeli ulang? | 2.789 dari 93.096 pelanggan (3,0%) |

### Keterlambatan per negara bagian (query 05)

Negara bagian dengan minimal 1.000 pesanan, diurutkan menurut persentase terlambat:

| Negara bagian | Pesanan | Terlambat | % terlambat |
|---|---:|---:|---:|
| CE | 1.273 | 176 | 13,8% |
| BA | 3.253 | 396 | 12,2% |
| RJ | 12.310 | 1.495 | 12,1% |
| ES | 1.992 | 214 | 10,7% |
| MG | 11.319 | 519 | 4,6% |
| SP | 40.399 | 1.817 | 4,5% |

SP memiliki jumlah pesanan terlambat terbanyak (1.817), tetapi hanya karena volumenya terbesar. Dalam persentase SP termasuk yang terbaik. RJ menonjol karena persentasenya tinggi **dan** jumlahnya besar (1.495 pesanan).

## Keputusan analisis dan keterbatasan

- **Batas minimum pesanan** pada query 05 menentukan hasil: dengan batas 100 pesanan, tiga teratas menjadi AL (21,5%), MA (17,5%), dan SE (15,4%), yang volumenya kecil. Batas 1.000 dipilih agar persentase cukup stabil.
- **Penggandaan baris:** `JOIN` ke `order_items` menghasilkan satu baris per barang, sehingga pesanan dihitung dengan `COUNT(DISTINCT order_id)`.
- **Pesanan tanpa review** (643) tidak masuk perhitungan % kecewa karena memakai `JOIN` biasa.
- **Pendapatan** adalah jumlah `price`, tanpa ongkos kirim. Kategori `unknown` tetap dihitung dalam total.
- Hubungan antara keterlambatan dan kekecewaan adalah **korelasi**, bukan bukti sebab-akibat; data tidak memuat alasan review.

## Cara menjalankan

1. Jalankan notebook `01_data_cleaning.ipynb` sampai folder `data/clean/` terisi.
2. Dari folder repositori: `python sql/build_database.py` (membuat `sql/olist.db`, tidak di-upload karena sekitar 105 MB).
3. Buka `sql/olist.db` di klien SQL seperti DBeaver, atau jalankan semua query sekaligus: `python sql/run_queries.py`.

Hanya memakai pustaka bawaan Python (`csv`, `sqlite3`).
