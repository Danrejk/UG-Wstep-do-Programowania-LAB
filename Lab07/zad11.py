def czy_pangram(napis):
    alfabet = "abcdefghijklmnopqrstuvwxyz"
    napis = napis.lower()
    for litera in alfabet:
        if litera not in napis:
            return False
    return True

print(czy_pangram("The quick brown fox jumps over the lazy dog."))
print(czy_pangram("Ala ma kota"))
