piosenki = {
    "Piosenka A": 5,
    "Piosenka B": 3,
    "Piosenka C": 5,
    "Piosenka D": 4
}

for tytul, ocena in piosenki.items():
    if ocena == 5:
        print(tytul)
