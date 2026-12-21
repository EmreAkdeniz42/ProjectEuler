# https://projecteuler.net/problem=18
# Finds the maximum total from top to bottom of a triangle of numbers, moving to adjacent numbers on the row below.
# Reads the triangle from ucgen.txt, one row per line, and splits each row into numbers.
# Works from the bottom row upwards: adds the larger of the two numbers below to each number, then removes the bottom row.
# When only the top row is left, it holds the maximum total. Prints it.

dosya = open("ucgen.txt", "r")

matrix = [line.replace("\n", "").split(" ") for line in dosya]


def topla(s1, s2):
    for i in range(len(s1)):
        s1[i] = int(s1[i]) + max(int(s2[i]), int(s2[i + 1]))
    return s1


for k in range(len(matrix) - 1, 0, -1):
    matrix[k - 1] = topla(matrix[k - 1], matrix[k])
    matrix.pop(k)

print(matrix)