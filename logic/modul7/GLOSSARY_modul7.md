# Glossary Modul 7

## Istilah Umum

| Istilah | Arti |
|---|---|
| Fact | Pernyataan yang dianggap benar |
| Rule (`:-`) | Kesimpulan berlaku jika semua syarat terpenuhi |
| Query (`?-`) | Pertanyaan ke Prolog |
| Predikat | Sifat atau hubungan |
| Atom | Nama objek tertentu, diawali huruf kecil |
| Variabel | Pengganti objek, diawali huruf besar atau `_` |
| Unifikasi | Mencocokkan dua pernyataan dengan mengisi variabel |
| Resolusi | Membuktikan goal dengan mencari kontradiksi dari negasinya |

## Predikat

| Nama | Arti |
|---|---|
| `tidak_kuat_menanjak(X, Y)` | Truk X tidak kuat menanjak di simpul Y |
| `lebar_jalan_sempit(R)` | Ruas R sempit |
| `hambatan_samping_tinggi(R)` | Hambatan samping ruas R tinggi |
| `evakuasi_lambat(S)` | Evakuasi di simpul S lambat |
| `lalu_lintas_padat(S)` | Lalu lintas di simpul S padat |
| `ruas_jalan(R, panjang(P), lebar(L), kapasitas(K))` | Data ruas R: panjang (km), lebar (m), kapasitas (skr/jam) |
| `ruas_kapasitas_rendah(X, Y)` | Ruas X berkapasitas Y, di bawah 1000 |
| `lebih_sempit_dari(X, Y)` | Ruas X lebih sempit dari ruas Y |
| `risiko_antrean(X, Y)` | Truk X di simpul Y berisiko menimbulkan antrean |
| `mogok(X, R, Mulai, Selesai)` | Truk X mogok di ruas R dari jam Mulai sampai Selesai |
| `ruas(R, A, B)` | Ruas R menghubungkan simpul A dan B |
| `kemacetan(R, T)` | Ruas R macet pada waktu T |
| `simpul_terdampak(S, T)` | Simpul S terdampak macet pada waktu T |

## Atom

| Atom | Arti |
|---|---|
| `truk_a` | Truk kontainer dalam kejadian ini |
| `n09`, `n10`, `n16` | Simpul (titik) pada graf |
| `ruas_n10_n16` dan sejenisnya | Ruas jalan di antara dua simpul |