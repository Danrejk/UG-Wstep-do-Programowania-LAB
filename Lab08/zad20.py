def splaszcz(lista):
    if not lista:
        return []
    if isinstance(lista[0], list):
        return splaszcz(lista[0]) + splaszcz(lista[1:])
    return [lista[0]] + splaszcz(lista[1:])

print(splaszcz([1, [2, [3, 4], 5], 6]))
