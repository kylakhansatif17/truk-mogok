% KB kasus truk mogok Jl. Radar Auri 
% Beberapa predikat memiliki fakta yang terpisah karena urutan ID mengikuti laporan.
% Deklarasi ini mengizinkan pengelompokan berdasarkan skenario dan asal data.
:- discontiguous ruas_sempit/1, hambatan_samping_tinggi/1, truk_kontainer/1, melintas/2.

% Simpan satu klausa per baris supaya pembaca diagram dapat mengenali kepala dan premis.
% ID setelah titik dipakai untuk mencocokkan klausa dengan referensi dan sumber.
% F01 sampai F08 berasal dari pengujian awal Modul 8.
% ===== Facts =====
% truk_a mewakili kendaraan pada kejadian di pertigaan Radar Auri.
truk_kontainer(truk_a).                        % F01
% Urutan argumen melintas adalah kendaraan lalu ruas yang dilalui.
% F02 mengikat lokasi truk A sehingga kondisi pada ruas lain tidak tercampur.
melintas(truk_a, ruas_n10_n16).                % F02
% Predikat ini menyatakan keberadaan tanjakan tanpa memodelkan sudut kemiringan.
ruas_menanjak(ruas_n10_n16).                   % F03
% Klasifikasi sempit mengacu pada data lebar ruas N10-N16 sebesar 5,79 meter.
ruas_sempit(ruas_n10_n16).                     % F04
% Kategori sangat tinggi pada tabel PKJI termasuk dalam predikat hambatan tinggi.
hambatan_samping_tinggi(ruas_n10_n16).         % F05
% F06 memisahkan kondisi kendaraan yang diamati dari risiko yang disimpulkan R01.
tidak_kuat_menanjak(truk_a).                   % F06
% N11-N12 menjadi pembanding karena ruas ini juga sempit, dengan lebar 5,77 meter.
ruas_sempit(ruas_n11_n12).                     % F07
% F07 dan F08 saja belum cukup untuk menyimpulkan kemacetan pada ruas pembanding.
hambatan_samping_tinggi(ruas_n11_n12).         % F08

% Kondisi simpul menurut model Modul 7.
% Durasi sekitar 90 menit dikategorikan lambat sebagai asumsi model.
% Argumen n10 adalah simpul lokasi kejadian, berbeda dari ruas_n10_n16.
evakuasi_lambat(n10).                           % F09
% Kepadatan pada simpul yang sama diperlukan agar kedua kondisi dapat dipakai R06.
lalu_lintas_padat(n10).                         % F10

% Arah hubungan: ruas penghubung menuju ruas yang macet.
% Relasi simpul dan ruas menjembatani fakta evakuasi dengan lokasi kemacetan.
ujung_ruas(n10, ruas_n10_n16).                  % F11
% Kedua ruas bertemu di N10. Model memakai satu arah propagasi antrean.
% Menukar urutan argumen akan mengubah ruas yang menerima dampak.
tersambung(ruas_n09_n10, ruas_n10_n16).         % F12
% Alternatif dari simpul N09 untuk arus yang semula menuju N10.
% N09 merupakan titik percabangan menuju N10 atau N21.
% F13 mendefinisikan pilihan awal pengalihan tanpa menjamin kapasitas rute lengkap.
jalur_alternatif(ruas_n09_n10, ruas_n09_n21).   % F13

% Kendaraan pembanding dalam simulasi, tanpa fakta kegagalan menanjak.
% F14 memungkinkan pengujian jenis kendaraan yang sama di dua lokasi berbeda.
truk_kontainer(truk_b).                         % F14
% Query melintas(X, ruas_n11_n12) mengikat X ke truk_b.
% KB tidak mencatat truk B gagal menanjak sehingga R02 belum terbukti untuk truk B.
melintas(truk_b, ruas_n11_n12).                 % F15

% X mewakili kendaraan dan R mewakili ruas yang sedang diperiksa.
% Pengulangan nama variabel pada satu klausa mempertahankan identitas objek.
% Koma di antara premis mengharuskan semua kondisi terpenuhi.
% ===== Rules =====
% Q01 memakai F01, F02 dan F03 untuk membuktikan risiko pada ruas tertentu.
% Keberadaan truk kontainer di ruas datar tidak memenuhi syarat tanjakan.
berisiko_mogok(X, R) :- truk_kontainer(X), melintas(X, R), ruas_menanjak(R).   % R01
% Q02 menambahkan syarat F06 pada hasil Q01.
% Modul 9 memakai rantai R01 dan R02 untuk pembuktian resolusi.
mogok_di(X, R) :- berisiko_mogok(X, R), tidak_kuat_menanjak(X).                % R02
% Q03 menyelesaikan rantai tiga langkah dengan memeriksa lebar ruas tempat truk mogok.
menutup_lajur(X, R) :- mogok_di(X, R), ruas_sempit(R).                         % R03
% Q04 membutuhkan bukti penutupan lajur dan hambatan samping pada R yang sama.
% Identitas kendaraan tidak diperlukan dalam kesimpulan tentang ruas.
kemacetan_di(R) :- menutup_lajur(_, R), hambatan_samping_tinggi(R).            % R04
% Query kustom perlu_pembatasan(R) mencari lokasi untuk evaluasi pembatasan truk.
% Aturan ini menyatakan rekomendasi kebijakan berdasarkan asumsi kelompok.
perlu_pembatasan(R) :- kemacetan_di(R), truk_kontainer(X), melintas(X, R).     % R05

% R06 mengikat antrean pada simpul ujung ruas yang mengalami kemacetan.
% Q06 menghasilkan pasangan ruas dan simpul sehingga lokasi antrean dapat ditelusuri.
% Tanpa F09, R04 masih dapat terbukti tetapi rantai pengalihan terhenti.
antrean_panjang(R, N) :- kemacetan_di(R), ujung_ruas(N, R), evakuasi_lambat(N), lalu_lintas_padat(N). % R06
% S adalah ruas penghubung, R adalah sumber gangguan.
% Q07 memakai F12 untuk menentukan ruas yang mengarah ke sumber kemacetan.
% Argumen anonim mengabaikan identitas simpul setelah R06 membuktikan antrean.
ikut_terdampak(S, R) :- tersambung(S, R), antrean_panjang(R, _). % R07
% Rekomendasi hanya muncul untuk ruas yang mempunyai alternatif di KB.
% Q08 mengikat S ke ruas terdampak dan A ke ruas alternatif dari F13.
% Kecocokan S pada dua premis mencegah pemilihan alternatif milik ruas lain.
perlu_dialihkan(S, A) :- ikut_terdampak(S, _), jalur_alternatif(S, A). % R08
