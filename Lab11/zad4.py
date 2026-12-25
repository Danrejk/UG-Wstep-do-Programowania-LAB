def sortuj_babelkowo(tab):
    wynik = tab.copy()
    n = len(wynik)
    for i in range(n):
        for j in range(0, n - i - 1):
            if wynik[j] > wynik[j + 1]:
                wynik[j], wynik[j + 1] = wynik[j + 1], wynik[j]
    return wynik
