# Consecutive Repeated Pairs Counter
# Counts how many times a number appears consecutively next to an equal neighbor.
#
# Input:  A list of numbers
# Output: Count of consecutive equal pairs
#
# Example: [1, 1, 2, 3, 3, 3] -> 3 pairs (1-1, 3-3, 3-3)

numbers = list(input("Enter list here (comma-separated): ").split(","))
numbers = [int(x.strip()) for x in numbers]

i = 1
count = 0

while i < len(numbers):
    if numbers[i] == numbers[i - 1]:
        count += 1
    i += 1

print("Number of consecutive repeated pairs:", count)
