def czy_wystepuje(lista, element):
    for x in lista:
        if x == element:
            return True
    return False

print(czy_wystepuje([4, 2, 7, 1, 9], 7))
print(czy_wystepuje([4, 2, 7, 1, 9], 5))
