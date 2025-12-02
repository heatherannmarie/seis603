class BankAccount:
    def __init__(self, accountNumber, fName, lName, streetAddress, city, state, zipCode, checkingAmount):
        self.accountNumber = accountNumber
        self.fName = fName
        self.lName = lName
        self.streetAddress = streetAddress
        self.city = city
        self.state = state
        self.zipCode = zipCode
        self.checkingAmount = checkingAmount
        print("Account is created. Account number is " + str(self.accountNumber))
    
    def addMoney(self, value):
        self.checkingAmount = self.checkingAmount + value
        print("Transaction processing...")
    
    def checkBalance(self):
        print("Current checking account balance: " + str(self.checkingAmount))

me = BankAccount(1612, 'Heatherann', 'Jackson', '2812 Lincoln St NE', 'Minneapolis', 'MN', 55418, 1000.00)

me.addMoney(396.87)

me.checkBalance()