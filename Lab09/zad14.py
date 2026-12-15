def tlumacz_slowo(slowo, slownik_tlumaczen):
    if slowo in slownik_tlumaczen:
        return slownik_tlumaczen[slowo]
    return "Brak tłumaczenia"

slownik = {"kot": "cat", "pies": "dog"}
print(tlumacz_slowo("kot", slownik))
print(tlumacz_slowo("ptak", slownik))

nowe_slowo = input("Podaj nowe słowo po polsku: ")
nowe_tlumaczenie = input("Podaj tłumaczenie: ")
slownik[nowe_slowo] = nowe_tlumaczenie
print(slownik)
