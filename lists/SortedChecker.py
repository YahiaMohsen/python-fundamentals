# Sorted List Checker
# Checks whether a list is sorted in ascending order.
# Returns True if sorted, False otherwise.
#
# Input:  A list of numbers
# Output: True or False
#
# Example: [1, 2, 3, 4] -> True | [1, 3, 2, 4] -> False

numbers = eval(input("Enter list here: "))
i = 0
is_sorted = True

while i < len(numbers) - 1:
    if numbers[i] > numbers[i + 1]:
        is_sorted = False
    i += 1

print(is_sorted)
