def odwroc_slownik(slownik):
    wynik = {}
    for key, value in slownik.items():
        wynik[value] = key
    return wynik

print(odwroc_slownik({"a": 1, "b": 2, "c": 3}))
