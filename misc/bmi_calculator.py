# BMI Calculator
# Calculates Body Mass Index (BMI) from weight and height,
# then categorizes the result.
#
# Formula: BMI = weight (kg) / height (m)^2
#
# Categories:
#   <= 18.5 : Underweight
#   18.5-25 : Fit
#   > 25    : Overweight
#
# Input:  Weight in kg, height in meters
# Output: BMI category

weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (m): "))

bmi = weight / height ** 2

if bmi <= 18.5:
    print("Underweight")
elif bmi <= 25:
    print("Fit")
else:
    print("Overweight")
