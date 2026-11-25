def czy_dodatnie(a, b, c):
    return a > 0 and b > 0 and c > 0

def czy_trojkat(a, b, c):
    if not czy_dodatnie(a, b, c):
        return 0
    if a + b > c and a + c > b and b + c > a:
        return 1
    return 0

print(czy_trojkat(3, 4, 5))
print(czy_trojkat(1, 2, 10))
print(czy_trojkat(-3, 4, 5))
