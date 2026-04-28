# Sorted List Checker
# Checks whether a list is sorted in ascending (non-decreasing) order.
#
# Input:  A list of numbers
# Output: True if sorted ascending, False otherwise
#
# Example: [1, 2, 3, 4] -> True | [1, 3, 2, 4] -> False

numbers = list(input("Enter list (comma-separated): ").split(","))
numbers = [int(x.strip()) for x in numbers]

i = 0
is_sorted = True

while i < len(numbers) - 1:
    if numbers[i] > numbers[i + 1]:
        is_sorted = False
    i += 1

print(is_sorted)
