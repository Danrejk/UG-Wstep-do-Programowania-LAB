def przesun_for(A, k):
    n = len(A)
    wynik = [0] * n
    for i in range(n):
        wynik[(i + k) % n] = A[i]
    return wynik

def przesun_bez_for(A, k):
    n = len(A)
    k = k % n
    return A[-k:] + A[:-k]

print(przesun_for([0, 1, 2, 3, 4], 2))
print(przesun_bez_for([0, 1, 2, 3, 4], 2))
