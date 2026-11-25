def bez_powtorzen(lista):
    wynik = []
    for x in lista:
        if x not in wynik:
            wynik.append(x)
    return wynik

print(bez_powtorzen([1, 2, 3, 2, 2, 4, 5, 3, 1]))
