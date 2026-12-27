from pyswip import Prolog

prolog = Prolog()

# 5 Facts dengan Struktur / Funktor (sumber: tabel_kapasitas_pkji.csv & ruas_radar_auri.csv)
# Format: ruas_jalan(IdRuas, panjang(Km), lebar(Meter), kapasitas(SkrPerJam))
prolog.assertz("ruas_jalan(ruas_n10_n16, panjang(0.211), lebar(5.79), kapasitas(922))")   # FS01
prolog.assertz("ruas_jalan(ruas_n09_n10, panjang(0.226), lebar(6.08), kapasitas(1213))")  # FS02
prolog.assertz("ruas_jalan(ruas_n11_n12, panjang(0.313), lebar(5.77), kapasitas(996))")   # FS03
prolog.assertz("ruas_jalan(ruas_n09_n21, panjang(0.315), lebar(4.21), kapasitas(698))")   # FS04
prolog.assertz("ruas_jalan(ruas_n21_n12, panjang(0.197), lebar(6.62), kapasitas(1130))")  # FS05

# Query verifikasi dengan variabel anonim (_)
kap_rendah = [(h["R"], h["K"]) for h in prolog.query("ruas_jalan(R, _, _, kapasitas(K)), K < 1000")]
lebar_sempit = [(h["R"], h["L"]) for h in prolog.query("ruas_jalan(R, _, lebar(L), _), L < 6.0")]

print("Ruas kapasitas < 1000 skr/jam:", kap_rendah)
print("Ruas lebar < 6.0 m:", lebar_sempit)
