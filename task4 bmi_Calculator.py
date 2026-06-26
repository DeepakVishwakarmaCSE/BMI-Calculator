height = float (input("enter your height in meter:"))
weight = float(input("enter your weight in kg:"))
height_square= height**2 
# Write your code here.
# Calculate the bmi using weight and height.
bmi =weight/height_square

print("Your BMI is:" , bmi)
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal Weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")