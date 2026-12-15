def filtruj_slownik(slownik, prog):
    wynik = {}
    for klucz, wartosc in slownik.items():
        if wartosc > prog:
            wynik[klucz] = wartosc
    return wynik

print(filtruj_slownik({"a": 10, "b": 5, "c": 20}, 7))
