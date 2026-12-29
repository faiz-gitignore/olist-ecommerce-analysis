# Analisis E-commerce Olist: Penjualan, Kepuasan Pelanggan, dan Segmentasi RFM

Analisis data transaksi e-commerce Brasil (Olist, Jan 2017 - Agu 2018) untuk menjawab tiga pertanyaan bisnis: **di mana penjualan terkonsentrasi, apa yang membuat pelanggan kecewa, dan pelanggan mana yang paling layak dikejar kembali.**

Dikerjakan dengan Python (pandas, matplotlib) di Google Colab, dashboard di Tableau Public, dan angka utamanya diperiksa ulang dengan SQL ([lihat folder `sql/`](sql/)).

**[Buka dashboard interaktif di Tableau Public](https://public.tableau.com/app/profile/faiz.aqila4547/viz/OlistE-commerceDashboard_17972390456650/Penjualan)** (3 halaman: Penjualan, Kepuasan, Segmen Pelanggan)

[![Halaman Kepuasan pada dashboard](images/05_dashboard_kepuasan.png)](https://public.tableau.com/app/profile/faiz.aqila4547/viz/OlistE-commerceDashboard_17972390456650/Kepuasan)

## Ringkasan temuan

| Pertanyaan | Temuan utama |
|---|---|
| Penjualan | Pendapatan tumbuh kuat sepanjang 2017 lalu mendatar di 2018. Top 10 kategori menyumbang 62,5% pendapatan, dan 3 negara bagian (SP, RJ, MG) menyumbang 63,4%. |
| Kepuasan | 12,8% pelanggan kecewa (skor 1-2). Pesanan terlambat hanya 6,7% dari total, tetapi 62,4% pelanggannya kecewa, dibandingkan 9,2% pada pesanan tepat waktu. |
| Segmentasi | 97,0% pelanggan hanya membeli sekali. Segmen "Can't lose" (15,3% pelanggan) menyumbang 30,3% pendapatan tetapi rata-rata sudah 392 hari tidak membeli. |

## Pertanyaan 1: Bagaimana kinerja penjualan?

![Pendapatan bulanan](images/01_monthly_revenue.png)

- Pendapatan tumbuh kuat sepanjang 2017, lalu mendatar di kisaran 830-980 ribu BRL per bulan pada 2018.
- Lonjakan pada 24 November 2017 (1.147 pesanan, sekitar 6,3 kali median harian) bertepatan dengan Black Friday. Kenaikannya datang dari jumlah pesanan (+63%), bukan nilai per pesanan (turun 6%). Ini dugaan, bukan bukti.
- Top 10 kategori menyumbang 62,5% pendapatan, tanpa satu kategori yang mendominasi. `bed_bath_table` unggul dari sisi jumlah barang terjual, sedangkan `watches_gifts` unggul dari sisi harga rata-rata (sekitar 199 BRL).
- Pendapatan terpusat secara geografis: SP 38,4%, RJ 13,3%, MG 11,7%. Tujuh dari 27 negara bagian sudah mencakup 80% pendapatan.

## Pertanyaan 2: Apa yang membuat pelanggan kecewa?

![Skor review: tepat waktu vs terlambat](images/03_review_vs_delay.png)

- Dari 95.560 pesanan yang punya review, 78,9% puas (skor 4-5) dan 12,8% kecewa (skor 1-2). Rata-rata skor 4,16 menutupi 1 dari 8 pelanggan yang kecewa, sehingga analisis memakai persentase kecewa sebagai ukuran utama.
- **Keterlambatan** adalah faktor terkuat: 62,4% kecewa pada pesanan terlambat vs 9,2% pada pesanan tepat waktu (selisih 53 poin). Terlambat 1-7 hari saja sudah membuat 49,4% pelanggan kecewa.
- Pesanan terlambat hanya 6,7% dari total, tetapi menyumbang sekitar sepertiga pelanggan yang kecewa.
- **Ongkos kirim** berpengaruh lebih kecil: 18,2% kecewa pada seperempat ongkos kirim termahal vs 9,1% pada termurah (selisih 9 poin). Pengaruh ini tetap ada pada pesanan tepat waktu (14,1% vs 7,2%), tetapi ongkos kirim relatif terhadap harga barang hampir tidak berpengaruh.

**Rekomendasi:** prioritaskan ketepatan pengiriman (target: menurunkan persentase pesanan terlambat, dipantau bersama persentase pelanggan kecewa per bulan), lalu tinjau pesanan dengan ongkos kirim tinggi.

## Pertanyaan 3: Pelanggan mana yang layak dikejar?

![Porsi pelanggan vs pendapatan per segmen](images/04_rfm_segments.png)

Segmentasi RFM terhadap 93.096 pelanggan unik. Karena 97% pelanggan hanya membeli sekali, Frequency tidak diberi skor 1-5 melainkan dibagi dua kelompok (1 kali vs 2 kali atau lebih); segmentasi utama bertumpu pada Recency dan Monetary.

| Segmen | % pelanggan | % pendapatan | Tindakan |
|---|---:|---:|---|
| Can't lose | 15,3% | 30,3% | Penawaran khusus terbatas waktu untuk mengajak kembali |
| Champions | 15,5% | 29,4% | Dorong pembelian kedua lewat rekomendasi produk, tanpa diskon besar |
| Loyal repeat | 1,9% | 3,7% | Keuntungan non-diskon (akses awal, layanan prioritas), minta ulasan |
| Need attention | 19,4% | 17,8% | Pengingat dan rekomendasi produk |
| New / small | 23,4% | 9,2% | Email otomatis berbiaya rendah |
| Lost / low value | 24,4% | 9,7% | Kampanye massal berbiaya rendah |

"Champions" di sini berarti pelanggan baru dengan belanja besar, bukan pelanggan yang terbukti setia; hanya segmen Loyal repeat yang terbukti membeli ulang.

## Keterbatasan

- Hasil di atas adalah **hubungan, bukan sebab-akibat**. Data tidak memuat alasan review, kualitas produk, jarak, atau berat barang.
- Analisis kepuasan hanya mencakup pelanggan yang menulis review.
- Jendela data sekitar 20 bulan, sehingga pembelian ulang di luar jendela tidak terhitung.
- Efektivitas tindakan per segmen belum terbukti karena tidak ada data respons terhadap promosi; sebaiknya diuji dulu lewat A/B test kecil.
- Pendapatan didefinisikan sebagai jumlah `price` (tanpa ongkos kirim).

## Keputusan pembersihan data

- Hanya pesanan berstatus `delivered` dengan tanggal tiba di pelanggan, periode Jan 2017 - Agu 2018 (99.441 menjadi 96.203 pesanan, 96,7% dipertahankan). Bulan-bulan awal dan akhir yang datanya sangat sedikit dikeluarkan.
- `customer_unique_id` dipakai untuk mengenali pelanggan, karena `customer_id` berganti di setiap pesanan.
- 610 produk tanpa kategori diberi label `unknown`: tetap dihitung di total, tidak masuk peringkat kategori.
- Satu review per pesanan (yang terbaru).
- Waktu pengiriman memakai median (10 hari) karena 285 pesanan (0,3%) tiba lebih dari 60 hari dan menarik rata-rata; pesanan tersebut tetap dipertahankan.
- Tabel `geolocation` tidak dipakai.

## Struktur repositori

```
olist-ecommerce-analysis/
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_sales_performance.ipynb
│   ├── 03_customer_satisfaction.ipynb
│   └── 04_rfm_segmentation.ipynb
├── dashboard/       # skrip penyiapan data untuk dashboard Tableau
├── sql/             # database SQLite dan 8 query (lihat sql/README.md)
├── data/            # lihat data/README.md (data mentah tidak di-upload)
├── images/          # grafik yang dipakai di README
├── requirements.txt
└── README.md
```

## Cara menjalankan

1. Jalankan notebook secara berurutan, mulai dari `01_data_cleaning.ipynb`. Notebook ini mengunduh dataset dari Kaggle lewat `kagglehub` (lihat `data/README.md`) dan menyimpan data bersih ke `data/clean/`, yang dibaca oleh notebook 02-04.
2. Jalankan `02`, `03`, lalu `04`.
3. Instal dependensi: `pip install -r requirements.txt`
4. Opsional: `python sql/build_database.py` lalu `python sql/run_queries.py` untuk mengulang analisis dengan SQL.

Catatan: setiap notebook Google Colab berjalan di mesin sendiri, sehingga folder `data/clean/` dari notebook 01 tidak otomatis terbaca di notebook lain. Cara paling mudah adalah menjalankan keempat notebook di Jupyter lokal. Di Colab, unggah folder `data/clean/` hasil notebook 01 ke sesi notebook yang ingin dijalankan.

## Sumber data

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle). Periksa lisensi dan ketentuan penggunaan pada halaman dataset.

## Tentang saya

Faiz Aqila Rianto | [GitHub](https://github.com/faiz-gitignore) | [LinkedIn](https://www.linkedin.com/in/faiz-aqila4334/)
