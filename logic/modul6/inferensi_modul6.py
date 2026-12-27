from pyswip import Prolog

prolog = Prolog()

# 10 Facts (tanpa titik di dalam assertz)
prolog.assertz("evakuasi_lambat")             # F01
prolog.assertz("pengalihan_arus_terbatas")    # F02 (asumsi skenario)
prolog.assertz("truk_menghalangi_lajur")      # F03
prolog.assertz("truk_membawa_kontainer")      # F04
prolog.assertz("truk_tidak_kuat_menanjak")    # F05
prolog.assertz("muatan_diduga_berlebih")      # F06 (asumsi skenario)
prolog.assertz("lebar_jalan_sempit")          # F07
prolog.assertz("geometri_tanjakan")           # F08
prolog.assertz("lalu_lintas_padat")           # F09
prolog.assertz("hambatan_samping_tinggi")     # F10

# 3 Rules
# R01
prolog.assertz(
    "kapasitas_ruas_berkurang :- truk_menghalangi_lajur, "
    "lebar_jalan_sempit, hambatan_samping_tinggi"
)
# R02 (berantai dari R01)
prolog.assertz(
    "kemacetan_berkepanjangan :- kapasitas_ruas_berkurang, "
    "lalu_lintas_padat, evakuasi_lambat"
)
# R03
prolog.assertz(
    "truk_kontainer_mogok_di_tanjakan :- truk_membawa_kontainer, "
    "truk_tidak_kuat_menanjak, geometri_tanjakan"
)

# Pengujian Query (Q01 - Q05)
print("Q01 (R01 - kapasitas_ruas_berkurang):", bool(list(prolog.query("kapasitas_ruas_berkurang"))))
print("Q02 (R02 - kemacetan_berkepanjangan):", bool(list(prolog.query("kemacetan_berkepanjangan"))))
print("Q03 (R03 - truk_kontainer_mogok_di_tanjakan):", bool(list(prolog.query("truk_kontainer_mogok_di_tanjakan"))))
print("Q04 (F07 - lebar_jalan_sempit):", bool(list(prolog.query("lebar_jalan_sempit"))))

# Q05: Uji negatif / batas KB (hapus F01 sementara)
list(prolog.query("retract(evakuasi_lambat)"))
print("Q05a (Tanpa F01, R01 - kapasitas_ruas_berkurang):", bool(list(prolog.query("kapasitas_ruas_berkurang"))))
print("Q05b (Tanpa F01, R02 - kemacetan_berkepanjangan):", bool(list(prolog.query("kemacetan_berkepanjangan"))))
prolog.assertz("evakuasi_lambat")  # kembalikan F01
