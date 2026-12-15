def replace(slownik, stare, nowe):
    for klucz in slownik:
        if slownik[klucz] == stare:
            slownik[klucz] = nowe

slownik = {"a": 1, "b": 2, "c": 1}
replace(slownik, 1, 99)
print(slownik)
