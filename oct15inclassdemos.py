nameAgeDict = {}

for x in range(0,3):

    name = input("Enter your name.")
    age = input("Please enter your age.")

    nameAgeDict[name] = age

nameParam = input("Please provide the name to look up the age")
print(nameAgeDict[nameParam])
