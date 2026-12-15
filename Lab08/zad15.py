def czy_palindrom(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return czy_palindrom(s[1:-1])

print(czy_palindrom("kajak"))
print(czy_palindrom("python"))
