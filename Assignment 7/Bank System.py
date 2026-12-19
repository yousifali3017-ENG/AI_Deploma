from abc import ABC, abstractmethod


class Account(ABC):

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass

class BankAccount:

    bank_name = "NBE Bank"
    total_accounts = 0

    @staticmethod
    def validate_account_number(account_number):
    
        if len(account_number) != 10:
            print("account number must be 10 numbers")
            
            return False
    
        if str(account_number).isdigit() == False:
            print("account number must be only numbers")
            
            return False
    
        return True

    def __init__(self, account_number, owner_name, balance):

        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid account number.")

        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

        BankAccount.total_accounts += 1

    @property
    def balance(self):
      return self.__balance

    @balance.setter
    def balance(self, value):

        number = str(value)

        if number.startswith("-"):
            if number[1:].isdigit():
                raise ValueError("Balance cannot be negative.")

        if number.isdigit() == False:
            raise ValueError("Balance must be a numeric value.")

        self.__balance = value

    def deposit(self, amount):

        if str(amount).isdigit() == False:
            print("Invalid deposit amount.")
            return

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.balance += amount

        print("Deposit successful.")
        print("Current Balance:", self.balance, "EGP")

    def withdraw(self, amount):

        if str(amount).isdigit() == False:
            print("Invalid withdrawal amount.")
            return

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Withdrawal failed: Insufficient balance.")
            return

        self.balance -= amount

        print("Withdrawal successful.")
        print("Current Balance:", self.balance, "EGP")
    
    def display_info(self):
        print("Bank Name:", BankAccount.bank_name)
        print("Account Owner:", self.owner_name)
        print("Account Number:", self.account_number)
        print("Current Balance:", self.balance, "EGP")

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts
    
    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

a1 = BankAccount("2503200703", "Yousif Ali", 10000)
a2 = BankAccount("2909200904", "Mohamed Ahmed", 5000)
a3 = BankAccount("2489632753", "Ahmed Ashraf", 5000)

a1.deposit(2000)

a1.deposit(-50)

a1.withdraw(2000)

a1.withdraw(20000)

try:
    a1.balance = - 1000

except ValueError as e:
    print("Error:", e)

try:
    invalid_account = BankAccount("4567890123", "Sara", -500)

except ValueError as e:
    print("Error:", e)

try:
    invalid_account = BankAccount("12345", "Ali", 1000)

except ValueError as e:
    print("Error:", e)

a1.deposit("abc")

try:
    test_account = Account()

except TypeError as e:
    print("Error: Cannot create an object from an abstract class.")

BankAccount.change_bank_name("QNB Bank")

print("New Bank Name:", BankAccount.bank_name)

print("Total Accounts:", BankAccount.get_total_accounts())
