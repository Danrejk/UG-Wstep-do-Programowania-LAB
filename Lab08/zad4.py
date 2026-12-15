def kwadrat(n):
    if n == 0:
        return 0
    return kwadrat(n-1) + n + n-1

print(kwadrat(5))
