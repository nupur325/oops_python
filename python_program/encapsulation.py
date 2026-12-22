class Bank:
    def __init__(self,balance):
        self.__balance = balance    #private variable -cannot be accessed directly
    def get_balance(self):  #getter method -reads private data
        #print('Balance:',self.__balance)   -one way but prints none
        return self.__balance
    def set_balance(self,balance):  #setter method -updates private data
        if balance>0:
            self.__balance=balance
        else:
            print('Insufficient balance')

b = Bank(5000)
#(b.get_balance() 
b.set_balance(-100)
print(b.get_balance())

class Student:
    def __init__(self,name,marks=0):
        self.name = name
        self.__marks = marks
    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        if 0<=marks<=100:   #validate marks before setting
            self.__marks=marks
        else:
            print('Enter marks between 0-100')

name = input('Enter name:')
marks=int(input('Enter marks:'))
s1=Student(name,marks)
new=int(input('Enter new marks:'))
s1.set_marks(new)   #set new marks using setter
print(s1.get_marks())