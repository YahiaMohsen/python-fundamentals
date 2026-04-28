# Maximum Value Finder
# Finds and returns the largest number in a list
# without using Python's built-in max() function.
#
# Input:  A list of numbers
# Output: The maximum value
#
# Example: [3, 7, 2, 9, 1] -> 9

numbers = eval(input("Enter list here: "))
champion = 0
i = 0

while i < len(numbers):
    if numbers[i] > champion:
        champion = numbers[i]
    i += 1

print("Maximum value:", champion)
