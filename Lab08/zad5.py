def suma_parzystych(n):
    if n < 2:
        return 0
    if n % 2 == 0:
        return n + suma_parzystych(n - 2)
    return suma_parzystych(n - 1)

print(suma_parzystych(6))
print(suma_parzystych(7))
