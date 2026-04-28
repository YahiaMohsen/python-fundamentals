# Star Square Pattern
# Prints an N x N square of stars.
# Uses two functions: line(n) prints a row of n stars,
# line_line(n) calls line(n) exactly n times.
#
# Input:  An integer N
# Output: An N x N square of stars
#
# Example (N=3):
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
