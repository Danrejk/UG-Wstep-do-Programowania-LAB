def najczestsza_wartosc(slownik):
    counts = {}
    for value in slownik.values():
        counts[value] = counts.get(value, 0) + 1
    most_frequent = max(counts, key=counts.get)
    for key, value in slownik.items():
        if value == most_frequent:
            return key

print(najczestsza_wartosc({"a": 1, "b": 2, "c": 1, "d": 3}))
