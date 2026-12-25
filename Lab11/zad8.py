def szyfr_cezara(tekst, przesuniecie):
    alfabet = "abcdefghijklmnopqrstuvwxyz"
    wynik = ""
    for znak in tekst:
        if znak.lower() in alfabet:
            index = alfabet.index(znak.lower())
            nowa = alfabet[(index + przesuniecie) % len(alfabet)]
            if znak.isupper():
                nowa = nowa.upper()
            wynik += nowa
        else:
            wynik += znak
    return wynik


def kopiuj_szyfr_cezara(zrodlo, cel, przesuniecie=3):
    with open(zrodlo, "r") as f:
        dane = f.read()
    zaszyfrowane = szyfr_cezara(dane, przesuniecie)
    with open(cel, "w") as f:
        f.write(zaszyfrowane)


if __name__ == "__main__":
    zrodlo = input("podaj path do plik source: ")
    cel = input("podaj path nazwe nowe plik: ")
    przesuniecie = int(input("podaj przesunięcie: "))
    kopiuj_szyfr_cezara(zrodlo, cel, przesuniecie)
