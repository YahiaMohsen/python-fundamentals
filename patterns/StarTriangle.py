# Star Triangle Pattern
# Prints a right-aligned triangle of stars with N rows.
# Uses two functions: line(n) prints a row of n stars,
# triangle(n) calls line() for each row from 1 to n.
#
# Input:  An integer N
# Output: A triangle pattern of stars
#
# Example (N=4):
#  *
#  **
#  ***
#  ****

def line(n):
    i = 1
    s = " "
    while i <= n:
        s += "*"
        i += 1
    print(s)

def triangle(n):
    i = 1
    while i <= n:
        line(i)
        i += 1

n = int(input("Enter number of rows: "))
triangle(n)
