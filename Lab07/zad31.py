def suma_elementow_for(dane):
    suma = 0
    for x in dane:
        suma += x
    return suma

def suma_elementow_bez_for(dane):
    return sum(dane)

print(suma_elementow_for([1, 2, 3, 4, 5]))
print(suma_elementow_for((1, 2, 3, 4, 5)))
print(suma_elementow_bez_for([1, 2, 3, 4, 5]))
print(suma_elementow_bez_for((1, 2, 3, 4, 5)))
