def addPlanet(name, density, db):
    nowa = {"nazwa": name, "gęstość": density}
    for i in range(len(db)):
        if db[i]["nazwa"] > name:
            db.insert(i, nowa)
            return db
    db.append(nowa)
    return db

def readPlanet(name, db):
    for planeta in db:
        if planeta["nazwa"] == name:
            return (planeta["nazwa"], planeta["gęstość"])
    return None

def updatePlanet(name, density, db):
    for planeta in db:
        if planeta["nazwa"] == name:
            planeta["gęstość"] = density
            return db
    return db

def deletePlanet(density, db):
    new_db = []
    for planeta in db:
        if planeta["gęstość"] >= density:
            new_db.append(planeta)
    return new_db

def searchPlanet(name, db):
    lewy = 0
    prawy = len(db) - 1
    while lewy <= prawy:
        srodek = (lewy + prawy) // 2
        if db[srodek]["nazwa"] == name:
            return srodek
        elif db[srodek]["nazwa"] < name:
            lewy = srodek + 1
        else:
            prawy = srodek - 1
    return -1

if __name__ == "__main__":
    db = [
        {"nazwa": "Mars", "gęstość": 5.427},
        {"nazwa": "Ziemia", "gęstość": 5.513}
    ]

    print(addPlanet("Wenus", 5.204, db))
    print(readPlanet("Ziemia", db))
    print(updatePlanet("Wenus", 4.212, db))
    print(searchPlanet("Wenus", db))
    print(searchPlanet("Pluta", db))
    print(deletePlanet(5.500, db))
