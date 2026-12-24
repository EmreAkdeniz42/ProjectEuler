# https://projecteuler.net/problem=22
# Finds the total of all the name scores in a file of first names.
# Reads the names from isimler.txt, splits them by commas, removes the quotes, and sorts them alphabetically.
# The score of a name is the sum of its letter values (A = 1, B = 2, ...) multiplied by its position in the sorted list.
# Adds up all the scores and prints the total.

isimler = open("isimler.txt", "r").read()

isimler = isimler.split(",")

for i in range(len(isimler)):
    isimler[i] = isimler[i][1:-1]

isimler = sorted(isimler)

alfabe = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

toplam = 0

for index, isim in enumerate(isimler):
    harf_toplam = 0
    for harf in isim:
        harf_toplam += alfabe.index(harf) + 1
    toplam += (index + 1) * harf_toplam

print(toplam)