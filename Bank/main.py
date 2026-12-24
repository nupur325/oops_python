class Bank:
    bank_name = 'SBI'       #class variable
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance
    def display(self):
        print('Bank_name:',Bank.bank_name)
        print('Customer name:',self.name)
        print('Balance:',self.balance)
        
    @classmethod        #class method - uses cls
    def change_bank(cls,bank_name):
        cls.bank_name = bank_name
    @staticmethod       #static method
    def check_balance(balance):
        if balance>=1000:
            return 'Balance maintained'
        else:
            return 'Insufficient'
name = input('Enter name:')
balance = int(input('Enter balance:'))
b1 = Bank(name,balance)
b1.display()
Bank.change_bank('BOI')
print(Bank.bank_name)
b1.display()        #calling again after changing bank
print(Bank.check_balance(balance))