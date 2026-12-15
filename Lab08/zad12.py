def head(lista):
    return lista[0]

def tail(lista):
    return lista[1:]

def IsEmpty(lista):
    return len(lista) == 0

def rewers(lista):
    if IsEmpty(lista):
        return []
    return rewers(tail(lista)) + [head(lista)]

lista = [1, 8, 7, 4]
print(rewers(lista))
