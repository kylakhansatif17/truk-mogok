import os
from pathlib import Path

from pyswip import Prolog

prolog = Prolog()
os.chdir(Path(__file__).resolve().parent)
prolog.consult("hoax.pl")

for predicate in ("menyebarkan_hoax", "anonim", "sulit_dilacak", "sulit_diberantas"):
    goal = f"{predicate}(akun1)"
    print(goal, bool(list(prolog.query(goal))))
