# https://projecteuler.net/problem=2
# Finds the sum of the even-valued Fibonacci terms that do not exceed four million.
# Generates the sequence two terms at a time, starting from 1 and 2.
# Adds each even term to the total, prints every term, then prints the sum.

ilk_sayi = 1

ikinci_sayi = 2

toplam = 0

while ilk_sayi <= 4000000:
    if ilk_sayi % 2 == 0:
        toplam += ilk_sayi
    if ikinci_sayi % 2 == 0:
        toplam += ikinci_sayi
    ilk_sayi = ikinci_sayi + ilk_sayi
    ikinci_sayi = ilk_sayi + ikinci_sayi

print(toplam)