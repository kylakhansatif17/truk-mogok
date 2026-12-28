from pyswip import Prolog

prolog = Prolog()

# 5 Facts berbasis variabel 
prolog.assertz("tidak_kuat_menanjak(truk_a, n10)")
prolog.assertz("lebar_jalan_sempit(ruas_n10_n16)")
prolog.assertz("hambatan_samping_tinggi(ruas_n10_n16)")
prolog.assertz("evakuasi_lambat(n10)")
prolog.assertz("lalu_lintas_padat(n10)")

# 5 Facts berstruktur 
prolog.assertz("ruas_jalan(ruas_n10_n16, panjang(0.211), lebar(5.79), kapasitas(922))")
prolog.assertz("ruas_jalan(ruas_n09_n10, panjang(0.226), lebar(6.08), kapasitas(1213))")
prolog.assertz("ruas_jalan(ruas_n11_n12, panjang(0.313), lebar(5.77), kapasitas(996))")
prolog.assertz("ruas_jalan(ruas_n09_n21, panjang(0.315), lebar(4.21), kapasitas(698))")
prolog.assertz("ruas_jalan(ruas_n21_n12, panjang(0.197), lebar(6.62), kapasitas(1130))")

# 3 Rules relasional 
prolog.assertz("ruas_kapasitas_rendah(X, Y) :- "
               "ruas_jalan(X, _, _, kapasitas(Y)), Y < 1000")
prolog.assertz("lebih_sempit_dari(X, Y) :- ruas_jalan(X, _, lebar(L1), _), "
               r"ruas_jalan(Y, _, lebar(L2), _), L1 < L2, X \= Y")
prolog.assertz("risiko_antrean(X, Y) :- tidak_kuat_menanjak(X, Y), "
               "evakuasi_lambat(Y), lalu_lintas_padat(Y)")

# Uji semua Rule (semua solusi)
for rule in ("ruas_kapasitas_rendah", "lebih_sempit_dari", "risiko_antrean"):
    hasil = [(h["X"], h["Y"]) for h in prolog.query(f"{rule}(X, Y)")]
    print(f"{rule}: {len(hasil)} solusi")
    for pasangan in hasil:
        print("   ", pasangan)


def cek(goal):
    print(goal, "->", bool(list(prolog.query(goal))))


print("\nUji negatif")
cek("ruas_kapasitas_rendah(ruas_n09_n10, K)")
cek("lebih_sempit_dari(ruas_n10_n16, ruas_n10_n16)")
cek("risiko_antrean(truk_a, n11)")

print("\nUji gabungan: Facts variabel dan struktur memakai ruas yang sama")
cek("lebar_jalan_sempit(R), hambatan_samping_tinggi(R), ruas_kapasitas_rendah(R, K)")