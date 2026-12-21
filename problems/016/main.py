# https://projecteuler.net/problem=16
# Finds the sum of the digits of the number 2^1000.
# Calculates the power, turns the result into a string, and converts each digit back to an integer.
# Adds up all the digits and prints the total.

s = 2 ** 1000

print(sum([int(x) for x in str(s)]))