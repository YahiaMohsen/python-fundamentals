# Even, Odd & Zero Statistics
# Analyzes a list of integers and reports:
#   - Count and sum of even numbers (excluding zero)
#   - Count and sum of odd numbers
#   - Count of zeros
#
# Input:  A list of integers
# Output: Stats for even, odd, and zero elements
#
# Example: [1, 2, 0, 3, 4] -> 2 evens (sum=6), 2 odds (sum=4), 1 zero

numbers = eval(input("Enter list: "))
even_count = 0
odd_count = 0
zero_count = 0
odd_sum = 0
even_sum = 0
i = 0

while i < len(numbers) - 1:
    if numbers[i] % 2 == 0 and numbers[i] != 0:
        even_count += 1
        even_sum += numbers[i]
    if numbers[i] == 0:
        zero_count += 1
    if numbers[i] % 2 == 1:
        odd_count += 1
        odd_sum += numbers[i]
    i += 1

print("Number of even numbers:", even_count, "| Sum:", even_sum)
print("Number of odd numbers:", odd_count, "| Sum:", odd_sum)
print("Number of zeros:", zero_count)
