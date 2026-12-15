# https://projecteuler.net/problem=5
# Finds the smallest positive number that is evenly divisible by all numbers from 1 to 20.
# Starts with 1 and goes through the numbers from 1 to 20.
# For each number, it finds the least common multiple (LCM) of the current result and that number.
# The LCM is calculated with the gcd formula: a * b // gcd(a, b).
# Prints the final result.

import math

sayi = 1

for bolen in range(1, 21):
    sayi = sayi * bolen // math.gcd(sayi, bolen)

print(sayi)