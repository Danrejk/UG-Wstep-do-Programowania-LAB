import random

def losowa_lista_for(n):
    lista = []
    for i in range(n):
        lista.append(random.randint(1, 100))
    return lista

def losowa_lista_while(n):
    lista = []
    i = 0
    while i < n:
        lista.append(random.randint(1, 100))
        i += 1
    return lista

print(losowa_lista_for(5))
print(losowa_lista_while(5))
