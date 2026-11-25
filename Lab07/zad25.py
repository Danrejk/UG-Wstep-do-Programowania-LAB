def czy_pierwiastek(n):
    if n == 1:
        return True
    kd = 1
    kg = n
    while kg - kd > 1:
        j = (kg + kd) // 2
        if j**2 == n:
            return True
        elif j**2 > n:
            kg = j
        else:
            kd = j
    return False

print(czy_pierwiastek(16))
print(czy_pierwiastek(20))
