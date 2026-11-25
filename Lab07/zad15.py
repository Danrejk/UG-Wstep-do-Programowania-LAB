def czy_wystepuje_posortowana(lista, element):
    lewy = 0
    prawy = len(lista) - 1
    while lewy <= prawy:
        srodek = (lewy + prawy) // 2
        if lista[srodek] == element:
            return True
        elif lista[srodek] < element:
            lewy = srodek + 1
        else:
            prawy = srodek - 1
    return False

print(czy_wystepuje_posortowana([1, 3, 5, 7, 9, 11], 7))
print(czy_wystepuje_posortowana([1, 3, 5, 7, 9, 11], 4))
