def stworz_histogram(lista):
    wynik = {}
    for x in lista:
        wynik[x] = wynik.get(x, 0) + 1
    return wynik

print(stworz_histogram([1, 2, 2, 3, 3, 3, 1]))
