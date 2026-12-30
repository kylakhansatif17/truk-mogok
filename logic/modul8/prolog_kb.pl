% KB kasus truk mogok Jl. Radar Auri 
:- discontiguous ruas_sempit/1, hambatan_samping_tinggi/1, truk_kontainer/1, melintas/2.

% ===== Facts =====
truk_kontainer(truk_a).                        % F01
melintas(truk_a, ruas_n10_n16).                % F02
ruas_menanjak(ruas_n10_n16).                   % F03
ruas_sempit(ruas_n10_n16).                     % F04
hambatan_samping_tinggi(ruas_n10_n16).         % F05
tidak_kuat_menanjak(truk_a).                   % F06
ruas_sempit(ruas_n11_n12).                     % F07
hambatan_samping_tinggi(ruas_n11_n12).         % F08

% Kondisi simpul menurut model Modul 7.
evakuasi_lambat(n10).                           % F09
lalu_lintas_padat(n10).                         % F10

% Arah hubungan: ruas penghubung menuju ruas yang macet.
ujung_ruas(n10, ruas_n10_n16).                  % F11
tersambung(ruas_n09_n10, ruas_n10_n16).         % F12
% Alternatif dari simpul N09 untuk arus yang semula menuju N10.
jalur_alternatif(ruas_n09_n10, ruas_n09_n21).   % F13

% Kendaraan pembanding dalam simulasi, tanpa fakta kegagalan menanjak.
truk_kontainer(truk_b).                         % F14
melintas(truk_b, ruas_n11_n12).                 % F15

% ===== Rules =====
berisiko_mogok(X, R) :- truk_kontainer(X), melintas(X, R), ruas_menanjak(R).   % R01
mogok_di(X, R) :- berisiko_mogok(X, R), tidak_kuat_menanjak(X).                % R02
menutup_lajur(X, R) :- mogok_di(X, R), ruas_sempit(R).                         % R03
kemacetan_di(R) :- menutup_lajur(_, R), hambatan_samping_tinggi(R).            % R04
perlu_pembatasan(R) :- kemacetan_di(R), truk_kontainer(X), melintas(X, R).     % R05

% R06 mengikat antrean pada simpul ujung ruas yang mengalami kemacetan.
antrean_panjang(R, N) :- kemacetan_di(R), ujung_ruas(N, R), evakuasi_lambat(N), lalu_lintas_padat(N). % R06
% S adalah ruas penghubung, R adalah sumber gangguan.
ikut_terdampak(S, R) :- tersambung(S, R), antrean_panjang(R, _). % R07
% Rekomendasi hanya muncul untuk ruas yang mempunyai alternatif di KB.
perlu_dialihkan(S, A) :- ikut_terdampak(S, _), jalur_alternatif(S, A). % R08
