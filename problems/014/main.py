# https://projecteuler.net/problem=14
# Finds the starting number under one million that produces the longest Collatz chain.
# collatz returns the next number: n / 2 if n is even, 3n + 1 if n is odd.
# For each starting number from 2 to 999999, counts the steps until it reaches 1.
# Keeps the longest step count and the starting number that produced it, then prints that starting number.

def collatz(n):
    if n % 2 == 0:
        return int(n / 2)
    return 3 * n + 1


maks = 0
cevap = 0

for sayi in range(2, 1000000):
    baslangic = sayi
    toplam = 0
    while sayi != 1:
        sayi = collatz(sayi)
        toplam += 1
    if toplam > maks:
        maks = toplam
        cevap = baslangic

print(cevap)