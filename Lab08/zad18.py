def najwiekszy(lista):
    if len(lista) == 1:
        return lista[0]
    m = najwiekszy(lista[1:])
    if lista[0] > m:
        return lista[0]
    return m

print(najwiekszy([3, 8, 2, 10, 5]))
