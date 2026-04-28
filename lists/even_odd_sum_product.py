# Even-Index Sum & Odd-Index Product
# Given a list, computes:
#   - Sum of elements at even indices (0, 2, 4, ...)
#   - Product of elements at odd indices (1, 3, 5, ...)
#
# Input:  A list of numbers (e.g. [1, 2, 3, 4, 5])
# Output: Sum of even-indexed elements, product of odd-indexed elements
#
# Example: [1, 2, 3, 4, 5] -> sum = 1+3+5 = 9, product = 2*4 = 8

numbers = list(input("Enter list here (comma-separated): ").split(","))
numbers = [int(x.strip()) for x in numbers]

i = 0
total = 0
product = 1

while i < len(numbers):
    if i % 2 == 0:
        total += numbers[i]
    else:
        product *= numbers[i]
    i += 1

print("Sum of even-indexed elements:", total)
print("Product of odd-indexed elements:", product)
