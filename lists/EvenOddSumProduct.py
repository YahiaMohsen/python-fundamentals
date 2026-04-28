# Even-Indexed Sum & Odd-Indexed Product
# Given a list, computes:
#   - The sum of elements at even indices (0, 2, 4, ...)
#   - The product of elements at odd indices (1, 3, 5, ...)
#
# Input:  A list of numbers e.g. [1, 2, 3, 4, 5]
# Output: Sum of even-indexed elements, product of odd-indexed elements
#
# Example: [1, 2, 3, 4, 5] -> sum = 1+3+5 = 9, product = 2*4 = 8

numbers = eval(input("Enter list here: "))
i = 0
total_sum = 0
product = 1

while i < len(numbers) - 1:
    if i % 2 == 0:
        total_sum += numbers[i]
    if i % 2 == 1:
        product *= numbers[i]
    i += 1

print("Your sum is:", total_sum, "and your product is:", product)
