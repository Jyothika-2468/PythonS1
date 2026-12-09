class Bank:
    def __init__(self, name, accno, acctype, balance):
        self.name = name
        self.accno = accno
        self.acctype = acctype
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Amount Deposited, Balance:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount Withdrawn")
        else:
            print("Insufficient Balance")

    def display(self):
        print("Name:", self.name)
        print("Account Number:", self.accno)
        print("Account Type:", self.acctype)
        print("Balance:", self.balance)


name = input("Enter Name:")
accno = int(input("Enter Account Number:"))
acctype = input("Enter Account Type:")
balance = float(input("Enter Balance:"))

b = Bank(name, accno, acctype, balance)

amount = float(input("Enter Deposit Amount:"))
b.deposit(amount)

amount = float(input("Enter Withdraw Amount:"))
b.withdraw(amount)

b.display()
