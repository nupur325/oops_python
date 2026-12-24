class Parent:          #base class
    def display(self):
        print('This is parent class')
class Child(Parent):        #derived/sub class
    def show(self):
        print('This is child class')
c1=Child()
c1.display()
c1.show()

#constructor in inheritance
class Person:
    def __init__(self,name):
        self.name=name
class Student(Person):
    def display(self):
        print('Name:',self.name)
s1=Student('Nupur')
s1.display()

#method overriding
class Person1:
    def show(self):
        print('This is parent class')
class Student1(Person1):
    def show(self): #parent and child class have same method name
        print('This is student class')
s2=Student1()
s2.show()   #o/p -- This is student class --student class overrides parent class