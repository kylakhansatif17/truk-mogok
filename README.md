# TRUK MOGOK: ANALISIS MAXIMUM FLOW DAN BOTTLENECK DI JL. RADAR AURI, DEPOK

Tugas Besar ETS Matematika Diskrit Lanjut 2026, Kelas 2A D4.


IDENTITAS KELOMPOK
--------------------------------------------------------------------------------
NIM        | Nama                      | Peran
-----------|---------------------------|-------------------------------------------
251524003  | Aulia Rahmi Taufik        | Anggota 2: Pemodelan graf dan skenario YAML
251524013  | Iman Satrio Wicaksono     | Anggota 4: Benchmark dan analisis
251524018  | Kyla Khansa               | Anggota 1: Isu, fishbone, dan dokumentasi
251524026  | Muhammad Salman Alfarisi  | Anggota 3: Pipeline dan algoritma


ISU YANG DIKAJI
--------------------------------------------------------------------------------
Pada Senin, 17 Maret 2025 sekitar pukul 13.30 WIB, sebuah truk kontainer mogok 
karena tidak kuat menanjak di pertigaan Jl. Radar Auri, Cimanggis, Depok. Lalu 
lintas baru lancar sekitar pukul 15.00 WIB (±90 menit), dan kemacetan mengekor 
hingga Jl. Putri Tunggal dan Taman Wiladatika.

Sumber: detikNews, 18 Maret 2025 
(https://news.detik.com/berita/d-7828306/truk-kontainer-mogok-di-jalan-sempit-berujung-horor-macet-di-depok)


PENDEKATAN
--------------------------------------------------------------------------------
- Jaringan jalan dimodelkan sebagai graph berarah berbobot (persimpangan = simpul, 
  ruas jalan = sisi, kapasitas = bobot).
- Kapasitas ruas dihitung dengan rumus PKJI: C = C0 x FCLJ x FCPA x FCHS x FCUK.
- Algoritma Basic: Ford-Fulkerson varian Edmonds-Karp (BFS), O(VE^2).
- Algoritma Advance: Dinic dengan Incremental Residual Repair, O(V^2E).
- Skenario dinamis: kondisi normal, truk mogok (kapasitas 0), lalu satu lajur 
  dibuka petugas.


HASIL UTAMA (GRAF JL. RADAR AURI, 23 SIMPUL DAN 41 SISI)
--------------------------------------------------------------------------------
Fase                       | Aliran maksimum (skr/jam) | Min-cut
---------------------------|---------------------------|------------------
Normal                     | 665,8                     | Ruas N01-N02
Truk mogok (tutup total)   | 0                         | Ruas N10-N16
Satu lajur dibuka (40%)    | 368,8                     | Ruas N10-N16

Edmonds-Karp dan Dinic memberi hasil yang sama. Pada perubahan kapasitas 
dinamis Dinic ±2,55 kali lebih cepat. Analisis lengkap ada di 
docs/ANALISIS_BAB6_BAB7.md.


STRUKTUR REPOSITORI
--------------------------------------------------------------------------------
Folder/File         | Isi
--------------------|-----------------------------------------------------------
core/               | Model graf, runner simulasi, observer, visualizer
algorithms/maxflow/ | ford_fulkerson.py dan dinic.py
cases/scenarios/    | File skenario YAML, termasuk 
                    | case_07_truk_mogok_radar_auri.yaml
scripts/            | run_simulation.py dan run_benchmark.py
tests/              | Unit test dan stress test
output/             | Hasil JSON trace dan plot PNG
docs/               | Dokumen Word, fishbone, slide, analisis Bab 6-7, data 
                    | observasi di docs/data/, bukti di docs/assets/


TUTORIAL PENGGUNAAN APLIKASI
--------------------------------------------------------------------------------

1. Persiapan
   Butuh Python (lihat .python-version). Dari folder root repo:

   git clone https://github.com/kylakhansatif17/truk-mogok.git
   cd truk-mogok
   pip install -r requirements.txt

### Visualisasi web dengan Streamlit

Dari folder utama proyek, setelah memasang dependensi, jalankan

```bash
python -m streamlit run streamlit_app.py
```

Buka http://localhost:8501 jika browser belum terbuka. Pilih kondisi jalan
dan algoritma untuk melihat aliran maksimum dan min-cut. Arahkan kursor ke
simpul atau panah untuk melihat detail. Tab Detail ruas memuat seluruh sisi.

Web membaca skenario Radar Auri langsung dari YAML melalui SimulationRunner.
Kedua arah jalan ditampilkan setelah semua perubahan pada fase yang sama
selesai. Diagram memakai tata letak skematis. Tidak perlu membuat PNG atau
JSON terlebih dahulu.

2. Jalankan test

   python -m pytest -v

   Semua test harus lulus sebelum menjalankan simulasi.

3. Jalankan simulasi

   python -m scripts.run_simulation cases/scenarios/case_07_truk_mogok_radar_auri.yaml -a ford_fulkerson --save-plots --no-show
   python -m scripts.run_simulation cases/scenarios/case_07_truk_mogok_radar_auri.yaml -a dinic --save-plots --no-show

   Program mencetak Max Flow dan Min-Cut. Hasilnya disimpan di output/:
   - output_<case_id>_<algo>.json berisi trace per langkah.
   - File PNG berisi plot graf dengan label flow/capacity, garis oranye 
     putus-putus untuk Min-Cut, dan garis merah tebal untuk ruas yang terganggu.

   Hapus --no-show bila ingin jendela plot ditampilkan.

4. Bandingkan algoritma

   python -m scripts.run_benchmark cases/scenarios/case_07_truk_mogok_radar_auri.yaml --compare ford_fulkerson dinic

   Tabel hasil memuat Steps, InitVal, PostVal, Runtime (ms), dan Min-Cut untuk 
   kedua algoritma.

5. Membuat skenario sendiri
   Salin file YAML yang ada, lalu ubah nodes, edges (setiap ruas punya weight 
   dan capacity), dan events bertipe DYNAMIC_EDGE_CAPACITY. Jalankan ulang 
   perintah pada langkah 3.

6. Tautan
- Link GitHub: https://github.com/kylakhansatif17/truk-mogok.git
- Link Youtube Video: https://youtu.be/iLE3gu9a8WA?si=Fsx7HMQLZIthhqee

## Aplikasi Inferensi Logika (Modul 8 dan EAS)

Syarat: **SWI-Prolog** sudah terpasang.

```
pip install -r requirements.txt
cd logic/modul8
python uji_kb.py
python -m streamlit run app_inferensi_kebijakan.py
```

Versi EAS memuat 15 fakta dan 8 aturan dari `prolog_kb.pl`. Delapan tombol uji mencakup antrean di N10, dampak pada N09–N10, dan usulan pengalihan ke N09–N21. Q05 menguji kegagalan pembuktian. Gunakan Query Kustom untuk mencoba `melintas(X,ruas_n11_n12)` atau `perlu_pembatasan(R)`.
Isi referensi dan glossary ada di `logic/modul8/referensi.json`.

## Kode Logika Modul 6 dan 7

Syarat: SWI-Prolog terpasang dan `pip install -r requirements.txt` sudah dijalankan.

```
cd logic/modul6
python inferensi_modul6.py

cd ../modul7
python integrasi_modul7.py
python tugas_c_modul7.py
```

Modul 6 menguji Facts dan Rules proposisional (Q01 sampai Q05). Modul 7 menguji Facts berstruktur, tiga Rules relasional, dan batasan waktu dan lokasi pada Tugas C.
