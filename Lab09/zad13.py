litery = "aąbcćdeęfghijklłmnńoóprsśtuwyzźżvxqAĄBCĆDEĘFGHIJKLŁMNŃOÓPRSŚTUWYZŹŻVXQ"
biale = " \t\n"

def zlicz_litery(tekst):
    wynik = {}
    for znak in tekst:
        if znak in litery:
            wynik[znak] = wynik.get(znak, 0) + 1
    return wynik

def zlicz_znaki(tekst):
    wynik = {}
    for znak in tekst:
        if znak not in biale:
            wynik[znak] = wynik.get(znak, 0) + 1
    return wynik

print(zlicz_litery("Ala ma kota! 123"))
print(zlicz_znaki("Ala ma kota! 123"))
