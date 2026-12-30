from pyswip import Prolog

prolog = Prolog()

# --- Facts (tanpa titik di dalam assertz) ---
for f in ["truk_kontainer(truk_a)", "melintas(truk_a, ruas_n10_n16)",
          "ruas_menanjak(ruas_n10_n16)", "ruas_sempit(ruas_n10_n16)",
          "hambatan_samping_tinggi(ruas_n10_n16)", "tidak_kuat_menanjak(truk_a)",
          "ruas_sempit(ruas_n11_n12)", "hambatan_samping_tinggi(ruas_n11_n12)"]:
    prolog.assertz(f)

# --- Rules ---
prolog.assertz("berisiko_mogok(X, R) :- truk_kontainer(X), melintas(X, R), ruas_menanjak(R)")
prolog.assertz("mogok_di(X, R) :- berisiko_mogok(X, R), tidak_kuat_menanjak(X)")
prolog.assertz("menutup_lajur(X, R) :- mogok_di(X, R), ruas_sempit(R)")
prolog.assertz("kemacetan_di(R) :- menutup_lajur(X, R), hambatan_samping_tinggi(R)")
prolog.assertz("perlu_pembatasan(R) :- kemacetan_di(R), truk_kontainer(X), melintas(X, R)")

# --- Uji inferensi ---
for i, q in enumerate([
    "berisiko_mogok(truk_a, ruas_n10_n16)",
    "mogok_di(truk_a, ruas_n10_n16)",
    "menutup_lajur(truk_a, ruas_n10_n16)",
    "kemacetan_di(ruas_n10_n16)",
    "mogok_di(truk_a, ruas_n11_n12)",
], 1):
    print(f"Q0{i} {q} ->", bool(list(prolog.query(q))))

print("Q06 perlu_pembatasan(R) ->", [s["R"] for s in prolog.query("perlu_pembatasan(R)")])