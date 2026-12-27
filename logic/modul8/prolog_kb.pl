% KB kasus truk mogok Jl. Radar Auri 
:- discontiguous ruas_sempit/1, hambatan_samping_tinggi/1.

% ===== Facts =====
truk_kontainer(truk_a).                        % F01
melintas(truk_a, ruas_n10_n16).                % F02
ruas_menanjak(ruas_n10_n16).                   % F03
ruas_sempit(ruas_n10_n16).                     % F04
hambatan_samping_tinggi(ruas_n10_n16).         % F05
tidak_kuat_menanjak(truk_a).                   % F06
ruas_sempit(ruas_n11_n12).                     % F07
hambatan_samping_tinggi(ruas_n11_n12).         % F08

% ===== Rules =====
berisiko_mogok(X, R) :- truk_kontainer(X), melintas(X, R), ruas_menanjak(R).   % R01
mogok_di(X, R) :- berisiko_mogok(X, R), tidak_kuat_menanjak(X).                % R02
menutup_lajur(X, R) :- mogok_di(X, R), ruas_sempit(R).                         % R03
kemacetan_di(R) :- menutup_lajur(_, R), hambatan_samping_tinggi(R).            % R04
perlu_pembatasan(R) :- kemacetan_di(R), truk_kontainer(X), melintas(X, R).     % R05