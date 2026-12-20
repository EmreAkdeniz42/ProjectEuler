# https://projecteuler.net/problem=12
# Finds the first triangular number that has more than 500 divisors.
# Builds the triangular numbers one by one by adding 2, 3, 4, ... to the previous one.
# carpan_sayisi counts the divisors up to the square root and doubles that count.
# Prints the first triangular number with more than 500 divisors.

import math

sayi = 0

baslangic = 1

eklenen_sayi = 2


def carpan_sayisi(s):
    x = 1
    for i in range(2, int(math.sqrt(s)) + 1):
        if s % i == 0:
            x += 1
    x *= 2
    return x

while True:
    baslangic += eklenen_sayi
    eklenen_sayi += 1
    if carpan_sayisi(baslangic) > 500:
        print(baslangic)
        break