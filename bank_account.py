from math import isfinite
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    @staticmethod
    def _validate_number(value, field_name):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field_name} must be a number.")
        if isinstance(value, float) and not isfinite(value):
            raise ValueError(f"{field_name} must be finite.")
    @property
    def balance(self):
        return self._balance
    @balance.setter
    def balance(self, value):
        self._validate_number(value, "Balance")
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value
    @staticmethod
    def _validate_amount(amount):
        BankAccount._validate_number(amount, "Transaction amount")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
    def deposit(self, amount):
        self._validate_amount(amount)
        self.balance += amount
    def withdraw(self, amount):
        self._validate_amount(amount)
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
account = BankAccount("Ali", 5000)
print(account.balance)
account.deposit(2000)
print(account.balance)
account.withdraw(1000)
print(account.balance)
try:
    account.balance = -500
except ValueError as e:
    print(e)