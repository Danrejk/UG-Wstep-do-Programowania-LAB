def suma_cyfr(n):
    if n < 10:
        return n
    return n % 10 + suma_cyfr(n // 10)

print(suma_cyfr(1234))
print(suma_cyfr(905))
