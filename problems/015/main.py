# https://projecteuler.net/problem=15
# Finds the number of routes through a 20x20 grid, moving only right and down.
# The number of routes equals the middle number of row 40 in Pascal's triangle, C(40, 20).
# Builds Pascal's triangle row by row, starting from [1, 1], for 40 more rows.
# Prints the largest number of each row with its row number.

dizi = [[1, 1]]

sira = 0

for i in range(40):
    eklenecek = []
    eklenecek.append(dizi[sira][0])
    for a in range(len(dizi)):
        eklenecek.append(dizi[sira][a] + dizi[sira][a + 1])

    eklenecek.append(dizi[sira][-1])

    dizi.append(eklenecek)

    sira += 1

x = 1

for i in dizi:
    print(max(i), x)
    x += 1