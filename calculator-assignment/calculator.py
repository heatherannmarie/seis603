from MyAwesomeMath import MyAwesomeMath

numA = input("Enter your first number: ")

numB = input("Enter your second number: ")

calculator = MyAwesomeMath(int(numA), int(numB))

print("1. ADDITION")
print("2. SUBTRACTION")
print("3. MULTIPLICATION")
print("4. DIVISION")
print("X: EXIT")

selection = input("Enter your choice of operation: ")

while selection.lower() != "x":
    if selection == "1":
        print(calculator.addition())
        print("1. ADDITION")
        print("2. SUBTRACTION")
        print("3. MULTIPLICATION")
        print("4. DIVISION")
        print("X: EXIT")
        selection = input("Enter your choice of operation: ")
    if selection == "2":
        print(calculator.subtraction())
        print("1. ADDITION")
        print("2. SUBTRACTION")
        print("3. MULTIPLICATION")
        print("4. DIVISION")
        print("X: EXIT")
        selection = input("Enter your choice of operation: ")
    if selection == "3":
        print(calculator.multiplication())
        print("1. ADDITION")
        print("2. SUBTRACTION")
        print("3. MULTIPLICATION")
        print("4. DIVISION")
        print("X: EXIT")
        selection = input("Enter your choice of operation: ")
    if selection == "4":
        print(calculator.division())
        print("1. ADDITION")
        print("2. SUBTRACTION")
        print("3. MULTIPLICATION")
        print("4. DIVISION")
        print("X: EXIT")
        selection = input("Enter your choice of operation: ")
    else:
        print("Invalid input, please try again.")
        print("1. ADDITION")
        print("2. SUBTRACTION")
        print("3. MULTIPLICATION")
        print("4. DIVISION")
        print("X: EXIT")
        selection = input("Enter your choice of operation: ")

print("Thank you, have a good day!")