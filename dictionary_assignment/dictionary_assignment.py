#load retailstoreitemdata.txt into program and parse it into dictionary
myItems = {}
myOrder = {}

with open("RetailStoreItemData.txt", "r") as file:
    next(file)
    for line in file:
        itemInfo = line.split(",")
        myItems[itemInfo[1].strip()] = itemInfo[-1].strip()

#get user input to look up dictionary items and ask how many they would like to buy
userInput = input("What item would you like to buy? Or select x to exit. ").strip()

while userInput != "x":
    print(userInput + " " + myItems[userInput] + " each")
    quantity = input("How many " + userInput.strip() + " would you like to buy? ")
    myOrder[userInput] = int(quantity) * float(myItems[userInput])
    print("Item added to your cart.")
    userInput = input("What item would you like to buy? Or select x to exit. ").strip()

cost = 0.00
for item in myOrder:
    cost = cost + float(myOrder[item])
cost = cost * 1.07

print("Total cost of this order is $" + str(f"{cost:.2f}"))