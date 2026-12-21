# https://projecteuler.net/problem=19
# Counts how many Sundays fell on the first of the month during the twentieth century (1 Jan 1901 to 31 Dec 2000).
# Goes through every month from 1900 to 2000 and keeps track of the weekday of the first day of each month.
# Moves to the next month by adding the number of days in the current month to the weekday index.
# Counts the months starting on a Sunday, skipping 1900, prints each one, then prints the total.

gunler = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

aylar = ["jan", "feb", "mar", "april", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]

uzunluk = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

yil = 1900

gun_index = 6

gun = gunler[gun_index]

ay = aylar[0]

toplam = 0

while yil != 2001:
    if yil % 4 == 0:
        uzunluk[1] = 29
    else:
        uzunluk[1] = 28
    for ay in aylar:
        if gun_index == 6 and yil != 1900:
            print(yil, ay, gunler[gun_index])
            toplam += 1
        index = aylar.index(ay)
        gun_sayisi = uzunluk[index]
        gun_index = (gun_index + gun_sayisi) % 7
    yil += 1

print(toplam)