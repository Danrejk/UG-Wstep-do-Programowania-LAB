def odwroc_liczbe(n, wynik=0):
    if n == 0:
        return wynik
    return odwroc_liczbe(n // 10, wynik * 10 + n % 10)

print(odwroc_liczbe(1234))
print(odwroc_liczbe(0))
