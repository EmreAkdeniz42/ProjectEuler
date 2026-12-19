# https://projecteuler.net/problem=1
# Finds the sum of all natural numbers below 1000 that are multiples of 3 or 5.
# Loops through 1 to 999 and adds each number divisible by 3 or 5.
# Prints the total.

toplam = 0
for a in range(1, 1000):
    if a % 3 == 0 or a % 5 == 0:
        toplam += a
print(toplam)