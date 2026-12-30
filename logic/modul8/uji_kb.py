"""Uji delapan inferensi EAS dengan KB yang dipakai aplikasi."""
import json
from pathlib import Path

from pyswip import Prolog

folder = Path(__file__).resolve().parent
queries = json.loads((folder / "referensi.json").read_text(encoding="utf-8"))["kesimpulan"]
prolog = Prolog()
prolog.consult((folder / "prolog_kb.pl").as_posix())

for kode, data in queries.items():
    query = data["query"]
    solusi = list(prolog.query(query))
    status = "VALID" if solusi else "TIDAK VALID"
    print(kode, query, status, [row for row in solusi if row] or "")

print("Kustom perlu_pembatasan(R) ->", list(prolog.query("perlu_pembatasan(R)")))
