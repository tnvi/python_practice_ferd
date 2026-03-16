Height = float(input("Enter your height in meters:"))
Weight = float(input("Enter your weight in kilograms:"))

if Height <= 0 or Weight <= 0:
    print("Height and weight must be positive numbers.")
    exit()

BMI = round(Weight/(Height**2),2)

if BMI <18.5: bmi_category = "underweight"
elif BMI <25:
	bmi_category = "normal weight"
elif BMI <30:
	bmi_category = "over weight"
else:
	bmi_category = "obese"

print("Your BMI is:", BMI, "\nCategory:", bmi_category)