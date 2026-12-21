# https://projecteuler.net/problem=17
# Finds how many letters are used when writing the numbers 1 to 1000 in words, without spaces and hyphens.
# Counts the words for 1-9, 10-19, the tens, the hundreds, and every combination of them.
# For numbers above 100 it adds 3 letters for the word "and", for example "onehundred and one".
# Adds 11 for "onethousand" at the end, and prints the total.

sayilar = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

ondan_yirmiye = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen",
                 "nineteen"]

ondalıklar = ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

yuzdelikler = ["onehundred", "twohundred", "threehundred", "fourhundred", "fivehundred", "sixhundred", "sevenhundred",
               "eighthundred", "ninehundred"]

sayi = 0

for i in sayilar:
    print(i, len(i))
    sayi += len(i)

for i in ondan_yirmiye:
    print(i, len(i))
    sayi += len(i)

for i in ondalıklar:
    print(i)
    sayi += len(i)
    for k in sayilar:
        print(i + " " + k)
        sayi += len(i + k)

for i in yuzdelikler:
    print(i, len(i))
    sayi += len(i)
    for k in sayilar:
        print(i + " and " + k, len(i + k) + 3)
        sayi += len(i + k) + 3
    for x in ondan_yirmiye:
        print(i + " and " + x, len(i + x) + 3)
        sayi += len(i + x) + 3
    for y in ondalıklar:
        print(i + " and " + y, len(i + y) + 3)
        sayi += len(i + y) + 3
        for a in sayilar:
            print(i + " and " + y + " " + a, len(i + y + a) + 3)
            sayi += len(i + y + a) + 3

print("one thousand", 11)
sayi += 11

print(sayi)