anonim(X) :- menyebarkan_hoax(X).
sulit_dilacak(X) :- anonim(X).
sulit_diberantas(X) :- sulit_dilacak(X).
menyebarkan_hoax(akun1).
