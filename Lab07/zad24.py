def f(x):
    return x**3 - 2 * x**2 + x - 7

def bisekcja_while(a, b):
    i = 0
    while i < 50:
        srodek = (a + b) / 2
        if f(srodek) == 0:
            return srodek
        elif f(a) * f(srodek) < 0:
            b = srodek
        else:
            a = srodek
        i += 1
    return (a + b) / 2

def bisekcja_for(a, b, kroki=50):
    for i in range(kroki):
        srodek = (a + b) / 2
        if f(srodek) == 0:
            return srodek
        elif f(a) * f(srodek) < 0:
            b = srodek
        else:
            a = srodek
    return (a + b) / 2

print(bisekcja_while(0, 3))
print(bisekcja_for(0, 3))
