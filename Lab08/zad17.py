def permutacje(s):
    if len(s) <= 1:
        return [s]
    wynik = []
    for i in range(len(s)):
        znak = s[i]
        reszta = s[:i] + s[i + 1:]
        for p in permutacje(reszta):
            wynik.append(znak + p)
    return wynik

print(permutacje("abc"))
