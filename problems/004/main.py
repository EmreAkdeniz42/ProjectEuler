# https://projecteuler.net/problem=4
# Finds the largest palindrome made from the product of two 3-digit numbers.
# Tries every pair of numbers from 999 down to 100, with b never larger than a.
# Checks if the product reads the same backwards, and prints the pair when it does.
# Keeps the largest palindrome found and prints it at the end.

x = 0

for a in range(999, 99, -1):
    for b in range(a, 99, -1):
        c = a * b
        c = str(c)
        if c == c[::-1]:
            if int(c) > x:
                x = int(c)

print(x)