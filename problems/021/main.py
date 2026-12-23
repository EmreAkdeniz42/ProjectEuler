# https://projecteuler.net/problem=21
# Finds the sum of all amicable numbers under 10000.
# d returns the sum of the proper divisors of a number, which are its divisors without itself.
# A number is amicable if d(d(n)) equals n and d(n) is a different number.
# Collects all such numbers below 10000, then prints the list and their sum.

def d(s):
    dizi = []
    for b in range(1, s):
        if s % b == 0:
            dizi.append(b)
    return sum(dizi)


sayilar = []

for sayi in range(2, 10001):
    toplam = d(sayi)
    if sayi == d(toplam):
        if toplam != sayi:
            sayilar.append(sayi)

print(sayilar,sum(sayilar))