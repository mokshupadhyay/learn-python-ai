"""Encapsulation & abstraction. Run: python3 04_encapsulation.py"""

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance      # _ = "internal use" convention
        self.__pin = "1234"          # name mangling (harder to access from outside)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    @property
    def balance(self):
        return self._balance

acct = BankAccount("Alice", 1000)
acct.deposit(500)
acct.withdraw(200)
print(f"{acct.owner}'s balance: ${acct.balance}")

# Users interact through methods, not raw _balance — that's encapsulation
