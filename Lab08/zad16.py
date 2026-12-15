def zliczanie(lst, n):
    if not lst:
        return 0
    if lst[0] == n:
        return 1 + zliczanie(lst[1:], n)
    return zliczanie(lst[1:], n)

print(zliczanie([1, 2, 3, 2, 4, 2], 2))
