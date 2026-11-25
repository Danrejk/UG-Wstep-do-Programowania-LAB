def powitaj_z_jezykiem(imie, jezyk="polski"):
    if jezyk == "polski":
        print("Cześć, " + imie + "!")
    elif jezyk == "angielski":
        print("Hello, " + imie + "!")
    elif jezyk == "niemiecki":
        print("Hallo, " + imie + "!")
    else:
        print("Cześć, " + imie + "!")

powitaj_z_jezykiem("Anna")
powitaj_z_jezykiem("Anna", "angielski")
powitaj_z_jezykiem("Anna", "niemiecki")
