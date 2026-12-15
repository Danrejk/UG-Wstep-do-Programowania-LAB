def czy_w_posortowanej(lista, x):
    srodek = len(lista) // 2
    if lista[srodek] == x:
        return True
    if lista[srodek] > x:
        return czy_w_posortowanej(lista[:srodek], x)
    return czy_w_posortowanej(lista[srodek + 1:], x)

print(czy_w_posortowanej([1, 3, 5, 7, 9], 5))
print(czy_w_posortowanej([1, 3, 5, 7, 9], 4))
