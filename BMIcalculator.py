weight = float(input("Tell me your weight in kg:"))
height = float(input("Tell me your height in meters:"))
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

print("Your BMI is:", calculate_bmi(weight, height))
if calculate_bmi(weight, height) < 18.5:
    print("You are underweight.")

elif 18.5 <= calculate_bmi(weight, height) < 24.9:
    print("You have a normal weight.")

elif 25 <= calculate_bmi(weight, height) < 29.9:
    print("You are overweight.")

elif 30 <= calculate_bmi(weight, height) < 39.9:
    print("You are obese.")

else:
    print("You are severely obese.")    