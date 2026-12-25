# https://projecteuler.net/problem=23
# Finds the sum of all positive integers that cannot be written as the sum of two abundant numbers.
# bolenler returns True if the sum of a number's proper divisors is greater than the number itself (an abundant number).
# Collects all abundant numbers from 12 up to 28110 in a list.
# For each number from 1 to 28122, checks if it can be written as the sum of two abundant numbers, adds it to the total if not.
# Prints the total and the time it took.

import time
def bolenler(sayi):
    toplam = 0
    for i in range(1, sayi):
        if sayi % i == 0:
            toplam += i
    if toplam > sayi:
        return True
    return False

a = time.time()

dizi = []

for i in range(12, 28111):
    if bolenler(i):
        dizi.append(i)

toplam = 0

for x in range(1, 28123):
    durum = False
    for index, eleman in enumerate(dizi):
        if eleman < x:
            if x - eleman in dizi[index:]:
                durum = True
                break
    if not durum:
        toplam += x

print(toplam)

print(time.time() - a)