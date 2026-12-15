def zlicz_wyrazy(tekst):
    wynik = {}
    for wyraz in tekst.split():
        wynik[wyraz] = wynik.get(wyraz, 0) + 1
    return wynik

print(zlicz_wyrazy("ala ma kota a kot ma ale"))
