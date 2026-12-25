from zad1 import addPlanet, readPlanet, updatePlanet, deletePlanet, searchPlanet


def przykladowa_baza():
    return [
        {"nazwa": "Mars", "gęstość": 5.427},
        {"nazwa": "Ziemia", "gęstość": 5.513}
    ]


def test_add_planet():
    db = przykladowa_baza()
    wynik = addPlanet("Wenus", 5.204, db)
    assert len(wynik) == 3
    assert wynik[1] == {"nazwa": "Wenus", "gęstość": 5.204}


def test_read_planet():
    db = przykladowa_baza()
    assert readPlanet("Ziemia", db) == ("Ziemia", 5.513)
    assert readPlanet("Pluton", db) is None


def test_update_planet():
    db = przykladowa_baza()
    updatePlanet("Mars", 3.933, db)
    assert readPlanet("Mars", db) == ("Mars", 3.933)


def test_delete_planet():
    db = przykladowa_baza()
    wynik = deletePlanet(5.5, db)
    assert wynik == [{"nazwa": "Ziemia", "gęstość": 5.513}]


def test_search_planet():
    db = przykladowa_baza()
    assert searchPlanet("Ziemia", db) == 1
    assert searchPlanet("Pluton", db) == -1
