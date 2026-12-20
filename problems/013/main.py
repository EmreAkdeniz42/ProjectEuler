# https://projecteuler.net/problem=13
# Finds the first ten digits of the sum of one hundred 50-digit numbers.
# Reads the numbers from sayilar.txt, one per line, and removes the newline from each.
# Converts each line to an integer and adds them all up.
# Prints the full sum.

x = sum(int(x.replace("\n","")) for x in open("sayilar.txt","r"))
print(x)