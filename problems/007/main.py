# https://projecteuler.net/problem=7
# Finds the 10001st prime number.
# asalmi checks if a number is prime by trial division with odd divisors up to its square root.
# The loop goes through the numbers one by one and counts the primes, printing each one.
# Prints the last prime found at the end.

import math


def asalmi(sayi):
    if sayi % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(sayi)) + 1, 2):
        if sayi % i == 0:
            return False
    return True


sayi = 2

toplam_asal_sayisi = 0

while toplam_asal_sayisi < 10000:
    if asalmi(sayi):
        #print(sayi)
        toplam_asal_sayisi += 1
    sayi += 1

print(sayi-1)