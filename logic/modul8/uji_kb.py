from pyswip import Prolog

prolog = Prolog()
prolog.consult("prolog_kb.pl")

for i, q in enumerate([
    "berisiko_mogok(truk_a, ruas_n10_n16)",
    "mogok_di(truk_a, ruas_n10_n16)",
    "menutup_lajur(truk_a, ruas_n10_n16)",
    "kemacetan_di(ruas_n10_n16)",
    "mogok_di(truk_a, ruas_n11_n12)",
], 1):
    print(f"Q0{i} {q} ->", bool(list(prolog.query(q))))