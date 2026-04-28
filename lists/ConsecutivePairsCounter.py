# Consecutive Pairs Counter
# Counts how many times two adjacent elements in a list are equal.
#
# Input:  A list of numbers e.g. [1, 1, 2, 3, 3]
# Output: Number of consecutive equal pairs
#
# Example: [1, 1, 2, 3, 3] -> 2 pairs

numbers = eval(input("Enter list here: "))
i = 1
count = 0

while i < len(numbers) - 1:
    if numbers[i] == numbers[i - 1]:
        count += 1
    i += 1

print("Number of consecutive repeated pairs:", count)
