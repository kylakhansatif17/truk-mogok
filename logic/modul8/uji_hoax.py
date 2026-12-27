from pathlib import Path

from pyswip import Prolog

prolog = Prolog()
prolog.consult(Path(__file__).with_name("hoax.pl").as_posix())

for predicate in ("menyebarkan_hoax", "anonim", "sulit_dilacak", "sulit_diberantas"):
    goal = f"{predicate}(akun1)"
    print(goal, bool(list(prolog.query(goal))))
