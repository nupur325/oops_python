# Paper 2: Bank Account Management System
# 40 Marks
# Easy – 8 Marks
# Q1. BankAccount class (4 marks)

# Create a BankAccount class with a constructor to initialize account number, account holder name and balance.

# Q2. Object creation and display (4 marks)

# Create an account object and display account details using a method.
# Moderate – 20 Marks
# Q3. Encapsulation (4 marks)

# Make the balance a private attribute. Implement getter and setter methods. The setter should not allow a negative balance.

# Q4. Business logic (4 marks)

# Implement the following methods:
# - deposit(amount)
# - withdraw(amount)
# Ensure that withdrawal is allowed only when sufficient balance is available.

# Q5. Composition (4 marks)

# Create a Bank class that contains multiple bank account objects in a list. Implement a method to display all accounts.

# Q6. Exception handling (4 marks)

# Handle invalid deposit and withdrawal amounts. Raise and handle an exception when the withdrawal amount exceeds the available balance.

# Q7. Module usage (4 marks)

# Use the random module to generate a random account number.

# Use the datetime module to store the account opening date.
# Difficult – 12 Marks
# Q8. Inheritance (4 marks)

# Create a SavingsAccount class that inherits from BankAccount. Add an interest rate and implement a method to calculate interest.

# Q9. Operator overloading (4 marks)

# Overload the + operator to add the balances of two bank account objects and return their total balance.

# Q10. Multithreading (4 marks)

# Create two threads to generate account statements for two different accounts.

# Use sleep() to simulate statement generation and join() to ensure both statements are completed.

from datetime import date
import threading

class BankAcoount:
    def __init__(self,acc_no, acc_name,balance,opening_date):
        self.acc_no = acc_no
        self.acc_name = acc_name
        self.__balance = balance
        self.opening_date = opening_date

#getter
    def get_balance(self):
        return self.__balance

#setter
    def set_balance(self.amount):
        if amount<0:
            raise ValueError("Balance cannot be negative")
        self.__balance = amount

    def display(self):
        print("\n---Account Details---")
        print("Account no:",self.acc_no)
        print("Account name:",self.acc_name)
        print("Balance",self.__balance)
        print("Opening date:",self.)opening_date

    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.__balance:
            raise ValueError("Amount be positive")
        self.__balance -= amount

    def __add__(self,other):
        return self.get_balance() + other.get_balance()

class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self,account):
        self.accounts.append(self.account)

    def display_accounts(self):
        for account in self.accounts:
            account.display()

class SavingsAccount(BankAccount):
    def init(self,acc_no,acc_name,balance,opening_date,rate):
        super().__init__(acc_no,acc_name,balance,opening_date)
        self.rate = rate

    def calculate_interests(self):
        return self.calculate_interests(
            self.get_balance(),self.rate
        )

account_data ={
   "1001": ["Rahul", 10000],
    "1002": ["Priya", 15000],
    "1003": ["Amit", 20000],
    "1004": ["Sneha", 25000] 
}

acc_no = input("Enter account number:")

if acc_no not in account_data:
    print("Account number not found")
else:
    name,balance = account_data[acc_no]