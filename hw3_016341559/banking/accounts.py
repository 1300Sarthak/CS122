from . import exceptions


class BankAccount:
    def __init__(self, owner_name, inital_balance=0.0):
        self.owner_name = owner_name
        self.balance = inital_balance

    def deposit(self, amount):
        # Check if amount is positive
        if amount <= 0:
            raise exceptions.InvalidAmountError("Amount must be positive")
        else:
            self.balance += amount

    def withdraw(self, amount):
        raise NotImplementedError("Subclasses must implement withdraw method")

    def __str__(self):
        # Fixed formatting
        return f'Account Owner: {self.owner_name}, Balance: ${self.balance:.2f}'


class SavingAccount(BankAccount):

    def __init__(self, owner_name, initial_balance=0.0):
        # Call the parent class constructor
        super().__init__(owner_name, initial_balance)
        self.withdrawal_fee = 2.00  # $2.00 fee for savings account

    def withdraw(self, amount):
        # Check if amount is positive
        if amount <= 0:
            raise exceptions.InvalidAmountError("Amount must be positive")

        # Check if we have enough money (amount + fee)
        total_cost = amount + self.withdrawal_fee
        if total_cost > self.balance:
            raise exceptions.InsufficientFundsError(
                "Not enough funds for withdrawal and fee")

        # Subtract both amount and fee from balance
        self.balance -= total_cost


class CheckingAccount(BankAccount):

    def __init__(self, owner_name, initial_balance=0.0):
        # Call the parent class constructor
        super().__init__(owner_name, initial_balance)
        self.withdrawal_fee = 1.00  # $1.00 fee for checking account

    def withdraw(self, amount):
        # Check if amount is positive
        if amount <= 0:
            raise exceptions.InvalidAmountError("Amount must be positive")

        # Check if we have enough money (amount + fee)
        total_cost = amount + self.withdrawal_fee
        if total_cost > self.balance:
            raise exceptions.InsufficientFundsError(
                "Not enough funds for withdrawal and fee")

        # Subtract both amount and fee from balance
        self.balance -= total_cost
