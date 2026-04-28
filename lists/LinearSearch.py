# Key Search (Linear Search)
# Checks whether a given key exists in a list.
# Returns True if found, False otherwise.
#
# Input:  A list and a key value
# Output: True or False
#
# Example: [1, 2, 3, 4], key=3 -> True

numbers = eval(input("Enter list: "))
key = eval(input("Enter key: "))
i = 0
found = False

while i < len(numbers) - 1:
    if key == numbers[i]:
        found = True
        break
    i += 1

print(found)
