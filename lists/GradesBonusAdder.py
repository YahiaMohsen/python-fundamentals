# Grades Bonus Adder
# Adds a bonus value to every grade in a list and prints the updated list.
#
# Input:  A list of grades and a bonus value
# Output: Updated grades list with bonus added to each element
#
# Example: [70, 80, 90], bonus=5 -> [75, 85, 95]

grades = eval(input("Enter grades list here: "))
bonus = eval(input("Enter bonus here: "))
i = 0

while i < len(grades):
    grades[i] += bonus
    i += 1

print("Updated grades:", grades)
