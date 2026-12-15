def potega(a, b):
    if b == 0:
        return 1
    return a * potega(a, b - 1)

print(potega(2, 5))
