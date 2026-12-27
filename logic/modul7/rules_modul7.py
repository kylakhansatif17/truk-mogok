from facts_struktur_modul7 import prolog

# Fakta Tugas A yang digunakan untuk menghubungkan kendaraan dan lokasi.
prolog.assertz("tidak_kuat_menanjak(truk_a, n10)")
prolog.assertz("evakuasi_lambat(n10)")
prolog.assertz("lalu_lintas_padat(n10)")

prolog.assertz("ruas_kapasitas_rendah(X, Y) :- ruas_jalan(X, _, _, kapasitas(Y)), Y < 1000")
prolog.assertz(
    "lebih_sempit_dari(X, Y) :- ruas_jalan(X, _, lebar(L1), _), "
    r"ruas_jalan(Y, _, lebar(L2), _), L1 < L2, X \= Y"
)
prolog.assertz(
    "risiko_antrean(X, Y) :- tidak_kuat_menanjak(X, Y), "
    "evakuasi_lambat(Y), lalu_lintas_padat(Y)"
)

for rule in ("ruas_kapasitas_rendah", "lebih_sempit_dari", "risiko_antrean"):
    answers = [(row["X"], row["Y"]) for row in prolog.query(f"{rule}(X, Y)")]
    print(rule, len(answers), answers)
