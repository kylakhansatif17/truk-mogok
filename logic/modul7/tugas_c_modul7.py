from pyswip import Prolog
prolog = Prolog()

# mogok(Kendaraan, Ruas, Mulai, Selesai), jam format HHMM
prolog.assertz("mogok(truk_a, ruas_n10_n16, 1330, 1500)")
# ruas(Nama, SimpulAwal, SimpulAkhir)
prolog.assertz("ruas(ruas_n10_n16, n10, n16)")

# Rule dengan waktu dan lokasi
prolog.assertz("kemacetan(R, T) :- mogok(_, R, Mulai, Selesai), T >= Mulai, T =< Selesai")
prolog.assertz("simpul_terdampak(S, T) :- kemacetan(R, T), (ruas(R, S, _) ; ruas(R, _, S))")

print("14.00 di ruas N10-N16:", bool(list(prolog.query("kemacetan(ruas_n10_n16, 1400)"))))
print("17.00 di ruas N10-N16:", bool(list(prolog.query("kemacetan(ruas_n10_n16, 1700)"))))
print("14.00 di ruas N11-N12:", bool(list(prolog.query("kemacetan(ruas_n11_n12, 1400)"))))
print("Simpul terdampak 14.00:", [h["S"] for h in prolog.query("simpul_terdampak(S, 1400)")])