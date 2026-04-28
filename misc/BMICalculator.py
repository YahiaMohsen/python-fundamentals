# BMI Calculator
# Calculates Body Mass Index (BMI) from weight and height,
# then classifies the result.
#
# Formula: BMI = weight (kg) / height (m)^2
#
# Input:  Weight in kg, height in meters
# Output: BMI classification (underweight / fit / overweight)
#
# Example: 70kg, 1.75m -> BMI = 22.9 -> fit

weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (m): "))

bmi = weight / height ** 2

if bmi <= 18.5:
    print("Underweight")
elif bmi <= 25:
    print("Fit")
else:
    print("Overweight")
