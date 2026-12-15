def odwroc_napis(s):
    if len(s) <= 1:
        return s
    return odwroc_napis(s[1:]) + s[0]

print(odwroc_napis("python"))
