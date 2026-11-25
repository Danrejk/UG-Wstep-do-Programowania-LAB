def wieksza(a, b):
    if a > b:
        return a
    return b

def najwieksza(a, b, c):
    return wieksza(wieksza(a, b), c)

print(najwieksza(4, 15, 9))
