# Maximum Value Finder
# Finds the largest number in a list without using the built-in max() function.
#
# Input:  A list of numbers
# Output: The maximum value in the list
#
# Example: [3, 7, 1, 9, 4] -> 9

numbers = list(input("Enter list (comma-separated): ").split(","))
numbers = [int(x.strip()) for x in numbers]

champion = numbers[0]
i = 1

while i < len(numbers):
    if numbers[i] > champion:
        champion = numbers[i]
    i += 1

print("Maximum value:", champion)
