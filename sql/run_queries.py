"""Jalankan semua query di sql/queries/ terhadap sql/olist.db dan cetak hasilnya.

Jalankan dari folder repositori:  python sql/run_queries.py
Buat database dulu dengan:        python sql/build_database.py
"""
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
con = sqlite3.connect(HERE / "olist.db")

for path in sorted((HERE / "queries").glob("*.sql")):
    cursor = con.execute(path.read_text(encoding="utf-8"))
    columns = [d[0] for d in cursor.description]
    print(f"\n== {path.name}")
    print(" | ".join(columns))
    for row in cursor.fetchall():
        print(" | ".join(str(v) for v in row))
