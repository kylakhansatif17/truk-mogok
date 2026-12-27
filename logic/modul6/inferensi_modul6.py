from pyswip import Prolog
prolog = Prolog()
 
# Facts (tanpa titik di dalam assertz)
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
 
print(bool(list(prolog.query("lebar_jalan_sempit"))))   # True

# R01
prolog.assertz("kapasitas_ruas_berkurang :- truk_menghalangi_lajur, "
               "lebar_jalan_sempit, hambatan_samping_tinggi")
# R02
prolog.assertz("kemacetan_berkepanjangan :- kapasitas_ruas_berkurang, "
               "lalu_lintas_padat, evakuasi_lambat")
# R03
prolog.assertz("truk_kontainer_mogok_di_tanjakan :- truk_membawa_kontainer, "
               "truk_tidak_kuat_menanjak, geometri_tanjakan")

# Uji Rules
print("R01:", bool(list(prolog.query("kapasitas_ruas_berkurang"))))
print("R02:", bool(list(prolog.query("kemacetan_berkepanjangan"))))
print("R03:", bool(list(prolog.query("truk_kontainer_mogok_di_tanjakan"))))

# Uji negatif: hapus F01
list(prolog.query("retract(evakuasi_lambat)"))
print("Tanpa F01, R01:", bool(list(prolog.query("kapasitas_ruas_berkurang"))))
print("Tanpa F01, R02:", bool(list(prolog.query("kemacetan_berkepanjangan"))))
prolog.assertz("evakuasi_lambat")  # kembalikan F01