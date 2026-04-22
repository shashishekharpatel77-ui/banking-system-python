class BankAccount:
    defaultAccNumber = 1000

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.accountNumber = BankAccount.defaultAccNumber
        BankAccount.defaultAccNumber = BankAccount.defaultAccNumber + 1
        print("Account created for", self.name)
        print("Initial balance:", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            print("Deposited:", amount)
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance")
        elif amount <= 0:
            print("Invalid amount")
        else:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)

    def getBalance(self):
        return self.balance

name = input("Enter your name: ")
balance = float(input("Enter initial balance: "))

acc = BankAccount(name, balance)

while True:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        amount = float(input("Enter amount: "))
        acc.deposit(amount)
        print("Balance:", acc.getBalance())

    elif choice == '2':
        amount = float(input("Enter amount: "))
        acc.withdraw(amount)
        if amount <= acc.getBalance() and amount > 0:
            print("Balance:", acc.getBalance())

    elif choice == '3':
        print("Current Balance:", acc.getBalance())

    elif choice == '4':
        print("Thank you")
        break

    else:
        print("Invalid choice")