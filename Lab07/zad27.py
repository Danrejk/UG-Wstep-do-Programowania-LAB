def sortuj_babelkowo_for(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

def sortuj_babelkowo_while(lista):
    n = len(lista)
    i = 0
    while i < n:
        j = 0
        while j < n - i - 1:
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
            j += 1
        i += 1
    return lista

print(sortuj_babelkowo_for([64, 34, 25, 12, 22, 11, 90]))
print(sortuj_babelkowo_while([64, 34, 25, 12, 22, 11, 90]))
