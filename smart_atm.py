class BankAccount:
    MIN_BALANCE = 100

    def __init__(self, name, balance=100):
        if balance < BankAccount.MIN_BALANCE:
            raise ValueError("Balance too low! Account cannot be created.")
        self.name = name
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Enter a Valid amount")
            return
        self._balance += amount
        print(f"deposit amount {amount} New Balance:{self._balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter valid amount")
            return
        if self._balance-amount <= BankAccount.MIN_BALANCE:
            print("Not allowed! Balance must stay above ₹100.")
            return
        self._balance -= amount
        print(f"withdraw amount {amount} New Balance:{self._balance}")

    def check_balance(self):
        print(f"{self.name} -> Balance:{self._balance}")

    def transfer_money(self, receiver, amount):
        if amount <= 0:
            print("Enter valid Amount")
            return
        if self._balance-amount <= BankAccount.MIN_BALANCE:
            print("Not allowed! Balance must stay above ₹100.")
            return
        self._balance -= amount
        receiver._balance += amount
        print(f"amount {amount} sent from {self.name} to {receiver.name}")
