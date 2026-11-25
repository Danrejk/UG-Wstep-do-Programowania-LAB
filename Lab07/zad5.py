def iloczyn_elementow(lista):
    iloczyn = 1
    for x in lista:
        iloczyn *= x
    return iloczyn

print(iloczyn_elementow([1, 2, 3, 4, 5]))
