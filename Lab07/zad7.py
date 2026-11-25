def sprawdz_przedzial(liczba):
    if 100 <= liczba <= 1000:
        return "mieści się od 100 do 1000"
    return "nie mieści się od 100 do 1000"

print(sprawdz_przedzial(500))
print(sprawdz_przedzial(50))
