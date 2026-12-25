def szukaj_w_posortowanej(tab, x):
    lewy = 0
    prawy = len(tab) - 1
    while lewy <= prawy:
        srodek = (lewy + prawy) // 2
        if tab[srodek] == x:
            return True
        elif tab[srodek] < x:
            lewy = srodek + 1
        else:
            prawy = srodek - 1
    return False
