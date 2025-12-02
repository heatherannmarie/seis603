import random

class Item:
    def __init__(self, Item_UPC, Item_Description, Item_Max_Qty, Item_Order_Threshold, Item_Replenishment_Order_Qty, Item_On_Hand, Item_Unit_Price):
        self.Item_UPC = Item_UPC
        self.Item_Description = Item_Description
        self.Item_Max_Qty = Item_Max_Qty
        self.Item_Order_Threshold = Item_Order_Threshold
        self.Item_Replenishment_Order_Qty = Item_Replenishment_Order_Qty
        self.Item_On_Hand = Item_On_Hand
        self.Item_Unit_Price = Item_Unit_Price

    def UpdateInventoryCount(self, numberOfUnits):
        self.Item_On_Hand += numberOfUnits
        return self.Item_On_Hand

#create inventory
inventory = {}
receipts = {}

with open("final_project\RetailStoreItemData.txt", "r") as file:
    next(file)
    for line in file:
        itemInfo = line.split(",")
        inventory[itemInfo[0].strip()] = Item(itemInfo[0].strip(), itemInfo[1].strip(), itemInfo[2].strip(),
                                              itemInfo[3].strip(), itemInfo[4].strip(), itemInfo[5].strip(), 
                                              itemInfo[6].strip())

#set cashier credentials
cashierUsername = "HJack"
cashierPassword = "PasswordsAreCool"

#cashier log in
print("Welcome to the POS System!")

attemptedUsername = input("Please enter your username: ")
attemptedPassword = input("Please enter your password: ")

loginAttempts = 0

while loginAttempts <3:
    if attemptedUsername == cashierUsername and attemptedPassword == cashierPassword:
        print("You are logged in.")
        break
    else:
            if loginAttempts != 2:
                print("Sorry, that username and password combination is incorrect. Please try again.")
                loginAttempts += 1
                attemptedUsername = input("Please enter your username: ")
                attemptedPassword = input("Please enter your password: ")
            else:
                 loginAttempts += 1
                 print("You are now locked out of your account due to multiple incorrect login attempts.")

#transaction loop
def getTransactionType():
    print("Please select an option: ")
    transactionType = input("1 = New Sale, 2 = Return Item(s), 3 = Backroom Operations, 9 = Exit ")
    return transactionType

def sellItem():
    UPC = input("Please enter the UPC: ")
    print("You entered " + str(inventory[UPC].Item_Description))
    print("Unit price is " + str(inventory[UPC].Item_Unit_Price))
    quantity = input("Enter quantity: ")
    totalPrice = inventory[UPC].Item_Unit_Price * quantity
    print("Total price is: " + str(totalPrice))

def returnItem():
    receiptNumber = input("Enter the receipt number: ")
    returnInput = input("1 = Return Single Item, 2 = Return All Items, 3 = Cancel Return")
    receipts[receiptNumber]

def generateReceipt():
    receiptNumber = random.randint(10000, 20000)
    return receiptNumber

transactionType = getTransactionType()
while transactionType != "9":
    if transactionType == "1":
        #sale logic here
        print("Starting new sale...")
        sellItem()
        cashierInput = input("1 = Sell Another Item, 2 = Return Item(s), 9 = Complete Sale")
        if cashierInput == "1":
            sellItem()
        elif cashierInput == "2":
            returnItem()
        else cashierInput == "9":

        transactionType = getTransactionType()
    elif transactionType == "2":
        #return logic here
        print("Starting new return...")
        transactionType = getTransactionType()
    elif transactionType == "3":
        #backroom operations loop here
        print("Loading inventory information...")
        transactionType = getTransactionType()
    else:
        print("Invalid input. Please try again.")
        transactionType = getTransactionType()

print("Exiting Application. Have a great day!")

#print receipt