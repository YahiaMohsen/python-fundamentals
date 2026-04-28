# Element Occurrence Finder
# Finds all positions where a given value x appears in a list,
# and reports the count and indices.
#
# Input:  A list of numbers and a search value x
# Output: Number of occurrences and their positions
#
# Example: [1, 3, 2, 3, 5], x=3 -> count=2, positions: 1 3

numbers = list(input("Enter list here (comma-separated): ").split(","))
numbers = [int(x.strip()) for x in numbers]
x = int(input("Enter x here: "))

i = 0
count = 0
positions = ""

while i < len(numbers):
    if x == numbers[i]:
        positions += str(i) + " "
        count += 1
    i += 1

if count == 0:
    print("The number of occurrences of", x, "is 0")
else:
    print("Number of occurrences:", count, "| Positions:", positions)
