oceny_przedmioty = {
    "Jan": {"matematyka": [5, 4], "fizyka": [5]},
    "Anna": {"matematyka": [4, 5], "fizyka": [3, 4]}
}

uczniowie = {
    1: "Jan",
    2: "Anna"
}

przedmioty = {
    1: "matematyka",
    2: "fizyka"
}

oceny_relacyjne = [
    {"uczen_id": 1, "przedmiot_id": 1, "oceny": [5, 4]},
    {"uczen_id": 1, "przedmiot_id": 2, "oceny": [5]},
    {"uczen_id": 2, "przedmiot_id": 1, "oceny": [4, 5]},
    {"uczen_id": 2, "przedmiot_id": 2, "oceny": [3, 4]}
]

print(oceny_przedmioty)
print(uczniowie)
print(przedmioty)
print(oceny_relacyjne)
