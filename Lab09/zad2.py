def ispermutation(L1, L2):
    if len(L1) != len(L2):
        return False
    return sorted(L1) == sorted(L2)

print(ispermutation([1, 2, 3], [3, 1, 2]))
print(ispermutation([1, 2, 2], [1, 1, 2]))
