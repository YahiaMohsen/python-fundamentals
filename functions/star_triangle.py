# Star Triangle Pattern
# Prints a right-angled triangle of stars with n rows.
# Uses two functions: line() to print a row, triangle() to build the shape.
#
# Input:  An integer n
# Output: Triangle pattern of stars
#
# Example (n=4):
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
