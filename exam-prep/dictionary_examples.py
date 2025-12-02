# nameAgeDict = {}

# for x in range(0,3):

#     name = input("Enter your name.")
#     age = input("Please enter your age.")

#     nameAgeDict[name] = age

# nameParam = input("Please provide the name to look up the age")
# print(nameAgeDict[nameParam])

x = {'a':1, 'b':2, 'c':3, 'd':4}

y = {'a':6, 'e':5, 'f':6}

print(x)
print(y)

del x['d']

z = x.setdefault('g', 7)

x.update(y)

print(x)