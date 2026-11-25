def suma_listy_for(lista):
    suma = 0
    for x in lista:
        suma += x
    return suma

def suma_listy_bez_for(lista):
    return sum(lista)

print(suma_listy_for([1, 2, 3, 4, 5]))
print(suma_listy_bez_for([1, 2, 3, 4, 5]))
