# Star Square Pattern
# Prints an N x N square of stars.
# Uses two functions: line() to print a row of n stars, square() to repeat it n times.
#
# Input:  An integer n
# Output: N x N square of stars
#
# Example (n=3):
#  ***
#  ***
#  ***

def line(n):
    i = 1
    s = " "
    while i <= n:
        s += "*"
        i += 1
    print(s)

def square(n):
    i = 1
    while i <= n:
        line(n)
        i += 1

n = int(input("Enter size: "))
square(n)
