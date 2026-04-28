# Grade Bonus Adder
# Adds a bonus value to every grade in a list and prints the updated list.
#
# Input:  A list of grades and a bonus value
# Output: Updated list with bonus added to each grade
#
# Example: [70, 80, 90], bonus=5 -> [75, 85, 95]

grades = list(input("Enter grades (comma-separated): ").split(","))
grades = [int(x.strip()) for x in grades]
bonus = int(input("Enter bonus: "))

i = 0
while i < len(grades):
    grades[i] += bonus
    i += 1

print("Updated grades:", grades)
