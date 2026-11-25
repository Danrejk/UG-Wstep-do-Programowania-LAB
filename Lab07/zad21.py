def ostatni_indeks_posortowana_while(lista, x):
    i = len(lista) - 1
    while i >= 0:
        if lista[i] == x:
            return i
        elif lista[i] < x:
            break
        i -= 1
    return -1

def ostatni_indeks_posortowana_for(lista, x):
    indeks = -1
    for i in range(len(lista)):
        if lista[i] == x:
            indeks = i
        elif lista[i] > x:
            break
    return indeks

print(ostatni_indeks_posortowana_while([1, 2, 5, 5, 5, 8, 9], 5))
print(ostatni_indeks_posortowana_for([1, 2, 5, 5, 5, 8, 9], 5))
