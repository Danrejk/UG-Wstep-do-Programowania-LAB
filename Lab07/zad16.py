def zamien(lista, i, j):
    lista[i], lista[j] = lista[j], lista[i]
    return lista

print(zamien([10, 20, 30, 40], 1, 3))
