# List Key Search
# Searches for a key value in a list and returns True if found, False otherwise.
# Implemented manually without using the 'in' operator.
#
# Input:  A list of numbers and a key to search for
# Output: True if key exists in the list, False otherwise
#
# Example: [1, 2, 3, 4], key=3 -> True

numbers = list(input("Enter list (comma-separated): ").split(","))
numbers = [int(x.strip()) for x in numbers]
key = int(input("Enter key: "))

i = 0
found = False

while i < len(numbers):
    if key == numbers[i]:
        found = True
        break
    i += 1

print(found)
