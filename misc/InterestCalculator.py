# Interest Calculator
# Calculates how many years it takes for an investment to reach a target amount
# given an annual interest rate using compound interest.
#
# Input:  Initial balance, interest rate (%), and target amount
# Output: Number of years needed to reach the target
#
# Example: $1000 at 5% interest to reach $2000 -> ~15 years

balance = float(input("Enter investment amount: "))
interest = float(input("Enter interest rate (in percent): "))
target = float(input("Enter target amount: "))

years = 0
while balance < target:
    balance += (balance * interest / 100)
    years += 1

print("You need", years, "year(s) to reach your target.")
