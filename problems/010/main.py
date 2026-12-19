# https://projecteuler.net/problem=10
# Finds the sum of all primes below two million.
# asalmi checks if a number is prime by trial division with odd divisors up to its square root.
# The loop goes through the numbers one by one and adds up the primes, starting with 2 and 3.
# Prints the total and the time it took.

import math
import time


def asalmi(sayi):
    if sayi % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(sayi)) + 1, 2):
        if sayi % i == 0:
            return False
    return True


toplam = 2

sayi = 3

a = time.time()

while sayi < 2_000_000:
    if asalmi(sayi):
        toplam += sayi
    sayi += 1

print(toplam)
print(time.time() - a)

#142913828922