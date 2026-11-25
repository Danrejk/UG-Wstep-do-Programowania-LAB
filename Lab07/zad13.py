def czy_posortowana(lista):
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            return False
    return True

print(czy_posortowana([1, 2, 2, 4, 5]))
print(czy_posortowana([1, 3, 2, 4]))
