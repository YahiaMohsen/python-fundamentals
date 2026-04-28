# Even, Odd & Zero Statistics
# Analyzes a list and counts even numbers, odd numbers, and zeros,
# along with their respective sums.
#
# Input:  A list of integers
# Output: Count and sum of even numbers, odd numbers, and count of zeros
#
# Example: [1, 2, 3, 0, 4] -> 2 even (sum=6), 2 odd (sum=4), 1 zero

numbers = list(input("Enter list (comma-separated): ").split(","))
numbers = [int(x.strip()) for x in numbers]

even_count = 0
odd_count = 0
zero_count = 0
odd_sum = 0
even_sum = 0

i = 0
while i < len(numbers):
    if numbers[i] == 0:
        zero_count += 1
    elif numbers[i] % 2 == 0:
        even_count += 1
        even_sum += numbers[i]
    else:
        odd_count += 1
        odd_sum += numbers[i]
    i += 1

print("Even numbers:", even_count, "| Sum:", even_sum)
print("Odd numbers:", odd_count, "| Sum:", odd_sum)
print("Zeros:", zero_count)
