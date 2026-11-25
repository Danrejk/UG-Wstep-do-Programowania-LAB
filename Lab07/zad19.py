import random

def losowa_rosnaca_for(n):
    lista = []
    aktualna = 0
    for i in range(n):
        aktualna += random.randint(0, 10)
        lista.append(aktualna)
    return lista

def losowa_rosnaca_while(n):
    lista = []
    aktualna = 0
    i = 0
    while i < n:
        aktualna += random.randint(0, 10)
        lista.append(aktualna)
        i += 1
    return lista

print(losowa_rosnaca_for(5))
print(losowa_rosnaca_while(5))
