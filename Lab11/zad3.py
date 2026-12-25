def sortuj_wybor_max(tab):
    wynik = tab.copy()
    n = len(wynik)
    for i in range(n - 1, 0, -1):
        max_idx = 0
        for j in range(1, i + 1):
            if wynik[j] > wynik[max_idx]:
                max_idx = j
        wynik[i], wynik[max_idx] = wynik[max_idx], wynik[i]
    return wynik
