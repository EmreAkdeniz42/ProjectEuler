# https://projecteuler.net/problem=3
# Finds the largest prime factor of a number.
# Checks divisors from the square root of the number downwards.
# Returns the first divisor that is also prime.
# asalmı checks primality by trial division up to the square root.

import math


def asalmı(sayı):
    if sayı < 2:
        return False
    x = int(math.sqrt(sayı)) + 1
    for i in range(2, x):
        if sayı % i == 0:
            return False
    return True


def carp_ayir(sayi):
    for i in range(int(math.sqrt(sayi)), 2, -1):
        if sayi % i == 0:
            if asalmı(i):
                return i


print(carp_ayir(600851475143))
