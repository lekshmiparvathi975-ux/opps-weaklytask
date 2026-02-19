class BankAccount:

    # Constructor to initialize account details
    def __init__(self, holder_name, account_number, balance):
        self.holder_name = holder_name
        self.account_number = account_number
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)

    # Method to withdraw money
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Amount withdrawn:", amount)

    # Method to display account details
    def display_balance(self):
        print("\nAccount Holder:", self.holder_name)
        print("Account Number:", self.account_number)
        print("Current Balance:", self.balance)


# Creating object
account1 = BankAccount("Lekshmi", "123456789", 5000)

# Calling methods
account1.display_balance()
account1.deposit(2000)
account1.withdraw(1500)
account1.display_balance()
