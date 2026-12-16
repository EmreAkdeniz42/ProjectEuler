# https://projecteuler.net/problem=6
# Finds the difference between the square of the sum and the sum of the squares of the first 100 natural numbers.
# Function x does it with loops. It adds up the squares and the numbers, squares the second sum, and prints the difference.
# Function y does the same with closed formulas, without any loops.
# Both print the two values and the final difference.

def x(sayi):
    t1 = 0
    t2 = 0

    for s in range(1, sayi + 1):
        t1 += s ** 2

    for s in range(1, sayi + 1):
        t2 += s

    t2 = t2 ** 2

x(100)

"""1^2 + 2^2 + .... n^2 = (n*n+1*2n+1)/6 = (n^2+n)*(2n+1)/6 = (2n^3 + 3n^2 +n)/6 = t1

1 + 2 + 3 + .... n = n*(n+1)/2

(n^2 + n) /2

(n^4 2*n^3 + n^2)/4

n^2*(n^2+2n+2)/4

n^4 + 2n^3 + 2n^2 /4 = t2"""


def y(n):
    t2 = ((n ** 4) + 2 * (n ** 3) + (n ** 2)) / 4
    t1 = (2 * (n ** 3) + 3 * (n ** 2) + n) / 6

    print(int(t2-t1))


y(100)