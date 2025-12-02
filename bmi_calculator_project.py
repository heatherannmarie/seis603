# BMI Calculator Project
# write ONE python function that calculates and classifies a BMI score
# User input should be validated against reasonable heights and weights for adults

def calculateBMI(height: float, weight: float) :
    
    if (not isinstance(height, float)) | (not isinstance(weight, float)):
        raise TypeError("height and weight variables not of type float")
    else:
        if height >= 120.0 or height <= 30:
            print("Error: height seems to be entered incorrectly- please try again.")
        elif weight >= 1000.0 or weight <= 30:
            print("Error: weight seems to be incorrectly entered- please try again.")
        else:
            # calculate the BMI
            BMI = (weight * 703) / (height) / (height)
            BMI = f"{BMI:.1f}"
            # note: BMI formula obtained from my.clevelandclinic.org

    if float(BMI) < 18.5:
        status = "Underweight"
    elif float(BMI) >= 18.5 and float(BMI) < 25.0:
        status = "Healthy"
    elif float(BMI) >= 25.0 and float(BMI) < 30.0:
        status = "Overweight"
    elif float(BMI) >= 30:
        status = "Obese"
    
    userStats = [height, weight, BMI, status]

    return userStats

userHeight = float(input("Please enter your height in inches. "))
userWeight = float(input("Please enter your weight in pounds. "))

userStats = calculateBMI(userHeight, userWeight)

print("\n***RESULTS***\n")
print("Your reported height is " + str(userStats[0]) + " inches.")
print("Your reported weight is " + str(userStats[1]) + " pounds.")
print("Your BMI is " + str(userStats[2]))
print("According to most health organizations, this places you in the " + str(userStats[3]) + " category.")