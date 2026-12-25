def kopiuj_plik(zrodlo, cel):
    with open(zrodlo, "rb") as file:
        dane = file.read()
    with open(cel, "wb") as file:
        file.write(dane)


if __name__ == "__main__":
    zrodlo = input("podaj path do plik source: ")
    cel = input("podaj path nazwe nowe plik: ")
    kopiuj_plik(zrodlo, cel)