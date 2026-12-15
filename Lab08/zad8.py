def NWD(a, b):
    if a == b:
        return a
    if a > b:
        return NWD(a - b, b)
    return NWD(a, b - a)

print(NWD(48, 18))
