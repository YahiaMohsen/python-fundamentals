# Element Search
# Searches for all occurrences of a value x in a list,
# reporting how many times it appears and at which positions.
#
# Input:  A list and a search value x
# Output: Count of occurrences and their index positions
#
# Example: [1, 3, 5, 3, 2], x=3 -> 2 occurrences at positions 1 3

numbers = eval(input("Enter list here: "))
x = eval(input("Enter x here: "))
i = 0
count = 0
positions = ""

while i < len(numbers) - 1:
    if x == numbers[i]:
        positions += str(i) + " "
        count += 1
    i += 1

if count == 0:
    print("The number of occurrences of", x, "is 0")
else:
    print("Number of occurrences:", count, "| Positions:", positions)
