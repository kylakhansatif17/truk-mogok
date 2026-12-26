# Pembagian tugas kelompok MDL · Modul 6–9

**Topik kelompok** — Kemacetan lalu lintas akibat truk kontainer mogok di Jalan Radar Auri, Cimanggis, Depok.

Gunakan nomor anggota yang sudah disepakati. Isi jawaban langsung di bagian yang sesuai pada dokumen Word tiap modul. Centang pekerjaan setelah hasilnya masuk ke dokumen atau kode dan diterima anggota yang memerlukannya.

## Cari bagianmu

| Anggota | Modul 6 | Modul 7 | Modul 8 | Modul 9 |
|---|---|---|---|---|
| 1 | Tiga Rules | Integrasi dan waktu/lokasi | Kode KB dan **desain visual Streamlit** | Resolusi |
| 2 | Isu dan fishbone | Tiga Rules relasional | Kasus hoax dan FOL proyek | Unifikasi body |
| 3 | Sepuluh Facts | Predikat dan informasi yang hilang | Desain KB dan lima inferensi | Klausa CNF |
| 4 | Kode dan tiga query | Struktur dan pilihan variabel | Analisis, uji visual dan screenshot | Unifikasi goal |

**Kesepakatan kerja tim.** Tabel, penomoran, pembagian pengujian dan standar tampilan di bawah membantu penggabungan hasil. Modul 8 meminta UI sederhana. Target desain yang lebih tinggi merupakan pilihan kelompok.

- Tulis predikat dan konstanta Prolog dalam `snake_case`, variabel diawali huruf kapital. Dalam `assertz("...")` hilangkan titik akhir. Dalam berkas `.pl` akhiri setiap klausa dengan titik.
- Beri ID pada Facts, Rules dan query, misalnya F01, R01 dan Q01. Gunakan ID yang sama di tabel, kode, visualisasi dan pembahasan dalam satu modul. Catat perubahan bentuk antar-modul.
- Bedakan data kejadian, hasil pemodelan graf dan asumsi simulasi. Cantumkan sumber atau alasan setiap asumsi. Simpan kode dan hasil uji tiap modul agar versi sebelumnya dapat dijalankan kembali.

## Modul 6 · Pemodelan akar masalah

**Urutan kerja** — Anggota 2 → 3 → 1 → 4. Anggota 4 bisa mulai menulis Facts setelah menerima tabel Anggota 3.

### Anggota 2 · Task02 Definisi Isu

- [x] Isi nama isu, diagram fishbone dan narasi tiga paragraf di Word. Keenam kategori ditampilkan. Metode, Lingkungan dan Material ditandai hijau sebagai fokus kelompok.
- [ ] Arahkan Anggota 3 ke diagram dan narasi Task02 sebagai dasar pemilihan akar masalah.

### Anggota 3 · Task03 Pemodelan Logika Proposisi

- [ ] Susun 10 pernyataan penyebab spesifik dari tiga kategori hijau. Diagram memuat sembilan butir. Uraikan butir gabungan seperti lebar dan geometri jalan menjadi dua aspek yang berbeda jika didukung data. Periksa juga analisis awal UTS.
- [ ] Isi tabel dengan ID, kategori, kalimat natural, nama Fact dan dasar pernyataan. Verifikasi dugaan seperti kelebihan muatan sebelum menyatakannya sebagai kejadian. Tandai asumsi yang hanya berlaku dalam skenario.
- [ ] Kirim tabel final ke Anggota 1 dan 4. Sepakati penamaan sebelum kode digabung.

### Anggota 1 · Task03 Implementasi Rules

- [ ] Buat tiga implikasi dari Facts yang tersedia. Tulis setiap aturan dalam bahasa natural dan Prolog. Cantumkan ID premis dan jelaskan kesimpulannya.
- [ ] Pastikan kesimpulan yang hendak diuji diperoleh melalui Rule. Kirim Rules ke Anggota 4 dan isi kolom *lesson learnt* bagian Rules berdasarkan hasil pengujian.

### Anggota 4 · Implementasi Facts dan Task04 Inferensi

- [ ] Buat skrip Python dengan PySwip. Masukkan seluruh 10 Facts melalui `prolog.assertz()`, lalu tambahkan tiga Rules. Tempel kode di bagian Word yang sesuai.
- [ ] Jalankan tiga query, masing-masing menguji kesimpulan satu Rule. Catat query, hasil aktual, Facts pendukung dan alasan hasilnya. Sertakan tangkapan layar Shell serta *lesson learnt* inferensi.
- [ ] Bagikan skrip dan hasil uji ke seluruh anggota.

**Setiap anggota** wajib mengerjakan kembali soal kelompok secara mandiri sesuai instruksi Modul 6. Jalankan kode sendiri dan tulis penjelasan hasil dengan pemahaman masing-masing.

## Modul 7 · Pemodelan logika orde pertama

**Urutan kerja** — Anggota 3 dan 4 menyepakati objek graf dan argumen predikat → Anggota 2 menyusun Rules → Anggota 1 menguji gabungan. Ketiga jawaban Tugas C masuk ke laporan.

### Anggota 3 · Tugas A dan C

- [ ] Tinjau kembali 10 akar masalah. Pilih lima Facts proposisional dan ubah menjadi lima predikat dengan minimal satu argumen yang mewakili objek atau simpul graf. Tampilkan kalimat asal, notasi FOL dan kode Prolog.
- [ ] Untuk analisis *loss of information*, pilih minimal satu pernyataan asli. Bandingkan dengan predikatnya dan jelaskan informasi yang hilang serta pengaruhnya pada kesimpulan.

### Anggota 4 · Tugas A dan C

- [ ] Buat lima Facts baru dengan struktur atau funktor untuk data kuantitatif atau kompleks yang relevan dengan graf berbobot. Cantumkan objek, arti argumen, satuan dan sumber data. Tulis kalimat natural, FOL dan Prolog.
- [ ] Kirim struktur ke Anggota 2 dan 1. Setelah Rules tersedia, pilih satu Rule dan jelaskan dampak penggunaan variabel dibanding konstanta terhadap pemakaian ulang pada ruas lain.

### Anggota 2 · Tugas B

- [ ] Buat tiga Rules relasional. **Setiap Rule memakai minimal dua variabel berbeda**, misalnya X dan Y. Jelaskan relasi antarobjek yang dihasilkan serta cara kedua variabel memperoleh nilai dari Facts.
- [ ] Tulis tiap Rule dalam bahasa natural, FOL dengan kuantor universal dan Prolog. Kirim ke Anggota 1 untuk diuji dan Anggota 4 untuk dianalisis.

### Anggota 1 · Tugas C dan integrasi

- [ ] Jelaskan batasan waktu dan ruang dalam model. Berikan minimal satu solusi Prolog yang konkret, misalnya penambahan argumen waktu dan lokasi pada kondisi lalu lintas.
- [ ] Gabungkan lima Facts predikat, lima Facts struktur dan tiga Rules. Untuk pemeriksaan tim, uji predikat, pengambilan nilai dari struktur dan relasi dua variabel. Simpan query, solusi dan tangkapan layar hasil.

## Modul 8 · Validitas kebijakan dan aplikasi Streamlit

**Urutan kerja** — Anggota 2 dapat memulai Tugas A bersamaan dengan Anggota 3 menyusun Tugas B. Setelah rancangan KB disepakati, Anggota 1 membuat aplikasi, Anggota 2 memformalkan Rules, Anggota 3 menjalankan query dan Anggota 4 memeriksa hasil.

### Anggota 2 · Tugas A dan Tugas B Tahap 2

- [ ] **Tugas A, kasus hoax.** Tuliskan tiga premis dari soal dalam FOL dengan ∀ dan →. Buat berkas KB dan implementasi PySwip berisi tiga Rules serta Fact bahwa akun1 menyebarkan hoax. Dokumentasikan fakta awal yang dipakai.
- [ ] Jalankan `sulit_diberantas(akun1)`, lampirkan hasil dan jelaskan urutan menyebarkan hoax → anonim → sulit dilacak → sulit diberantas. Jelaskan penerapan Modus Ponens berulang serta cara merangkai implikasi dengan Hypothetical Syllogism. Isi *lesson learnt* Tugas A.
- [ ] **Tugas B, kasus truk.** Terjemahkan kelima Rules Anggota 3 ke FOL dengan ∀, ∧ dan →. Isi tabel Struktur Argumen untuk rantai tiga langkah, termasuk Premis 1–3, fakta spesifik dan kesimpulan. Tuliskan formulasi P1–P3 pada kolom modul dan sertakan semua syarat pendukung. Kirim ke Anggota 4.

### Anggota 3 · Tugas B Tahap 1 dan pengujian inferensi

- [ ] Isi topik dan rumuskan satu argumen kebijakan terkait kemacetan yang akan diuji. Definisikan minimal enam predikat dan tiga konstanta beserta maknanya.
- [ ] Susun minimal delapan Facts termasuk fakta spesifik yang diuji, serta minimal lima Rules. Setiap Rule harus memakai variabel dan minimal dua predikat dalam body. Pastikan semua syarat tambahan tersedia di KB.
- [ ] Rancang lima query bersama Anggota 1. Cakupan pilihan tim meliputi satu langkah, rantai dua langkah, rantai tiga langkah, gabungan beberapa kondisi serta satu pengujian saat syarat belum terpenuhi. Tandai rantai dua langkah paling kompleks untuk Modul 9.
- [ ] Jalankan kelimanya pada KB final. Kirim tabel ID, query, hasil aktual, Facts dan Rules yang terlibat ke Anggota 4. Untuk hasil gagal, sebutkan syarat yang gagal dibuktikan.

### Anggota 1 · Tugas B Tahap 2 dan 4 · Penanggung jawab visualisasi

- [ ] Implementasikan KB kasus truk di Python dengan PySwip. Siapkan `prolog_kb.pl` dan modifikasi template modul menjadi `app_inferensi_streamlit.py`. Pastikan hasil kelima query di aplikasi sama dengan hasil skrip Python.
- [ ] Sediakan tampilan KB, pilihan lima inferensi, tombol jalankan, input query kustom dan hasilnya. Jalankan dari folder aplikasi dengan `streamlit run app_inferensi_streamlit.py`.
- [ ] **Rancang tampilan utama.** Gunakan judul kasus, ringkasan jumlah Facts dan Rules dari KB, serta tiga tab yang jelas untuk Basis Pengetahuan, Uji Inferensi dan Query Kustom. Buat daftar Facts dan Rules mudah dicari berdasarkan ID atau predikat.
- [ ] **Jadikan alur pembuktian sebagai visual utama.** Saat query dipilih, tampilkan simpul fakta awal → aturan → kesimpulan antara → hasil akhir. Tampilkan syarat tambahan sebagai cabang yang masuk ke aturan terkait. Beri nomor langkah dan label singkat berbahasa Indonesia. Sediakan detail untuk melihat sintaks Prolog dan nilai variabel.
- [ ] **Tampilkan hasil sesuai eksekusi.** Sorot cabang yang berhasil dan tandai titik berhenti ketika syarat belum terbukti. Bedakan status “Terbukti”, “Belum terbukti” dan “Query tidak valid” dengan teks, ikon dan warna. Gunakan jejak yang telah diverifikasi untuk lima query pilihan. Untuk query kustom tampilkan solusi aktual yang tersedia.
- [ ] **Rapikan desain.** Gunakan latar terang, teks gelap, aksen hijau yang selaras dengan fishbone dan warna jingga untuk syarat yang belum terpenuhi. Atur jarak, ukuran huruf dan arah panah agar label terbaca saat dimasukkan ke Word. Uji pada layar laptop dan jendela sempit. Serahkan aplikasi beserta cara menjalankannya kepada Anggota 4.

### Anggota 4 · Tugas B Tahap 3 dan dokumentasi Tahap 4

- [ ] Susun lima baris analisis. Untuk setiap query cantumkan hasil, jenis inferensi, FOL, fakta awal, urutan penerapan Rules dan kesimpulan. Jelaskan syarat yang belum terpenuhi jika pembuktian gagal.
- [ ] Cocokkan alur visual dengan tabel analisis. Periksa keterbacaan label, panah, kontras dan hasil query kustom. Laporkan ketidaksesuaian kepada Anggota 1 untuk diperbaiki sebelum mengambil gambar.
- [ ] Masukkan tiga screenshot wajib ke Word, masing-masing dengan keterangan gambar. Tampilkan gambaran umum KB, bukti uji rantai tiga langkah dan bukti uji query kustom. Isi *lesson learnt* Tugas B.

## Modul 9 · Unifikasi dan resolusi

**Gunakan satu rantai dua langkah yang sama dari KB kasus truk Modul 8.** Anggota 4 membagikan pilihan terlebih dahulu. Anggota 2 dan 3 dapat bekerja bersamaan, lalu Anggota 1 menyelesaikan pembuktian teoretis tanpa kode tambahan.

### Anggota 4 · Tugas A, unifikasi goal

- [ ] Pilih inferensi dua langkah paling kompleks. Cantumkan ID query, goal konkret, kedua Rules dalam Prolog dan seluruh Facts pendukung. Bagikan kepada tim.
- [ ] Cocokkan goal dengan head Rule terakhir. Tulis MGU (substitusi paling umum), hasil substitusi dan seluruh subgoal yang masih harus dibuktikan.

### Anggota 2 · Tugas A, unifikasi body

- [ ] Lanjutkan dari subgoal Anggota 4. Cocokkan setiap bagian body dengan head Rule atau Fact yang sesuai hingga semua syarat terbukti. Tulis MGU pada tiap langkah, termasuk substitusi kosong jika sudah identik.
- [ ] Ringkas premis, fakta spesifik, fakta pendukung dan konsekuensi rantai yang sama. Serahkan ke Anggota 3 untuk pengecekan klausa.

### Anggota 3 · Tugas B, bentuk klausa dan negasi

- [ ] Ubah kedua Rules beserta seluruh Facts pendukung ke CNF. Untuk body majemuk gunakan bentuk (A ∧ B) → C yang setara dengan ¬A ∨ ¬B ∨ C.
- [ ] Tambahkan negasi goal sebagai klausa tersendiri. Jelaskan tujuan sangkalan, beri nomor seluruh klausa dan serahkan ke Anggota 1.

### Anggota 1 · Tugas B, pembuktian resolusi

- [ ] Buat tabel berisi nomor langkah, pasangan klausa, literal yang berlawanan, MGU dan klausa hasil. Selesaikan seluruh syarat hingga mencapai klausa kosong □.
- [ ] Jelaskan mengapa kontradiksi antara KB dan negasi goal membuktikan goal. Isi *lesson learnt* akhir Modul 9.

## Pemeriksaan akhir kelompok

- [ ] Setiap anggota sudah mengisi bagian Word yang menjadi tanggung jawabnya dan memeriksa kembali kolom *lesson learnt* pada template, termasuk bagian praktikum pendahuluan masing-masing.
- [ ] Anggota 3 mencocokkan istilah dan data antar-modul. Anggota 2 memeriksa kesesuaian FOL, premis dan kesimpulan.
- [ ] Anggota 1 menjalankan ulang kode dan aplikasi dari awal. Anggota 4 memeriksa semua gambar dan hasil pengujian pada ukuran cetak.
- [ ] Tim menggabungkan satu dokumen kerja per modul dan memastikan pengerjaan ulang individu Modul 6 selesai. Ikuti ketentuan pengumpulan dosen untuk berkas akhir.
