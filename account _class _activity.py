class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount

    def statement(self):
        print(f"Account ({self.owner}): {self.balance} ETB")


class SavingsAccount(Account):
    def __init__(self, owner, number, balance, rate):
        super().__init__(owner, number, balance)
        self.rate = rate

    def add_interest(self):
        interest = self.balance * self.rate
        self.deposit(interest)

    def statement(self):
        print(f"SAVINGS - {self.owner}: {self.balance} ETB (Rate: {self.rate})")


class CurrentAccount(Account):
    def __init__(self, owner, number, balance, overdraft):
        super().__init__(owner, number, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if amount > (self.balance + self.overdraft):
            print("Error: Overdraft limit exceeded!")
        else:
            self._Account__balance -= amount
            print(f"Withdrew {amount} successfully.")

    def statement(self):
        print(f"CURRENT - {self.owner}: {self.balance} ETB (Overdraft: {self.overdraft})")


bank_accounts = [
    SavingsAccount("Almaz", "S-101", 5000, 0.05),
    CurrentAccount("Dawit", "C-202", 1200, 1000),
    Account("Student", "G-303", 100)
]

print("--- Addis Bank Daily Report ---")
for acc in bank_accounts:
    acc.statement()