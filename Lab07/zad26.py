def sortuj_wybor_for(lista):
    n = len(lista)
    for i in range(n - 1, 0, -1):
        indeks_max = 0
        for j in range(1, i + 1):
            if lista[j] > lista[indeks_max]:
                indeks_max = j
        lista[i], lista[indeks_max] = lista[indeks_max], lista[i]
    return lista

def sortuj_wybor_while(lista):
    i = len(lista) - 1
    while i > 0:
        indeks_max = 0
        j = 1
        while j <= i:
            if lista[j] > lista[indeks_max]:
                indeks_max = j
            j += 1
        lista[i], lista[indeks_max] = lista[indeks_max], lista[i]
        i -= 1
    return lista

print(sortuj_wybor_for([64, 25, 12, 22, 11]))
print(sortuj_wybor_while([64, 25, 12, 22, 11]))
