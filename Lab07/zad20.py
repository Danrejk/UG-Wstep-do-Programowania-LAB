def ostatni_indeks_for(lista, x):
    indeks = -1
    for i in range(len(lista)):
        if lista[i] == x:
            indeks = i
    return indeks

def ostatni_indeks_while(lista, x):
    i = len(lista) - 1
    while i >= 0:
        if lista[i] == x:
            return i
        i -= 1
    return -1

print(ostatni_indeks_for([3, 5, 2, 5, 8, 5, 1], 5))
print(ostatni_indeks_while([3, 5, 2, 5, 8, 5, 1], 5))
