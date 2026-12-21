# https://projecteuler.net/problem=20
# Finds the sum of the digits of 100! (100 factorial).
# Multiplies the numbers from 100 down to 1 to get the factorial.
# Turns the result into a string, converts each digit back to an integer, and adds them up.
# Prints the total.

t = 1

for i in range(100, 0, -1):
    t *= i

print(sum([int(i) for i in str(t)]))