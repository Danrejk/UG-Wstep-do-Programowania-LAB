import re

def kopiuj_zamien_tak_na_nie(zrodlo, cel):
    with open(zrodlo, "r") as f:
        dane = f.read()
    nowe_dane = re.sub(r"\btak\b", "nie", dane)
    with open(cel, "w") as f:
        f.write(nowe_dane)


if __name__ == "__main__":
    zrodlo = input("podaj path do plik source: ")
    cel = input("podaj path nazwe nowe plik: ")
    kopiuj_zamien_tak_na_nie(zrodlo, cel)
