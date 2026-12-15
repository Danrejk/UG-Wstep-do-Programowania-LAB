alfabet = "aąbcćdeęfghijklłmnńoóprsśtuwxyzżź"
szyfr = {}
for i in range(len(alfabet)):
    szyfr[alfabet[i]] = alfabet[(i + 3) % len(alfabet)]
    szyfr[alfabet[i].upper()] = alfabet[(i + 3) % len(alfabet)].upper()

wiadomosc = "MĘŻNY BĄDŹ, CHROŃ PUŁK TWÓJ I SZEŚĆ FLAG"
zakodowana = ""
for znak in wiadomosc:
    if znak in szyfr:
        zakodowana += szyfr[znak]
    else:
        zakodowana += znak

print(zakodowana)
