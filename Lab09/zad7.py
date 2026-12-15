def odkoduj(wiadomosc, szyfr):
    odwrotny = {v: k for k, v in szyfr.items()}
    wynik = ""
    for znak in wiadomosc:
        if znak in odwrotny:
            wynik += odwrotny[znak]
        else:
            wynik += znak
    return wynik

alfabet = "aąbcćdeęfghijklłmnńoóprsśtuwyzźż"
szyfr = {}
for i in range(len(alfabet)):
    szyfr[alfabet[i]] = alfabet[(i + 3) % len(alfabet)]
    szyfr[alfabet[i].upper()] = alfabet[(i + 3) % len(alfabet)].upper()

zakodowana = "OŻĄPŹ DĆFĄ, EJTPQ RWNM VYŚL K UĄGUE INĆI"
print(odkoduj(zakodowana, szyfr))
