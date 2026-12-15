def suma_odwrotnosci(n):
    if n == 1:
        return 1
    return (1 / n) + suma_odwrotnosci(n - 1)

print(suma_odwrotnosci(4))
