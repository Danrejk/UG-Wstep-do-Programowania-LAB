def polacz_slowniki(slownik1, slownik2):
    wynik = slownik1.copy()
    for key, value in slownik2.items():
        wynik[key] = wynik.get(key, 0) + value
    return wynik

print(polacz_slowniki({"a": 1, "b": 2}, {"b": 3, "c": 4}))
