class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print("Name: ",self.name)
        print("Age: ",self.age)
s1 = Student('Nupur',21)
s1.display()

class Employee:
    def __init__(self,ename,salary):
        self.ename = ename
        self.salary = salary
    def display(self):
        print("Employee name:",self.ename)
        print("Salary:",self.salary)

# ename = input("Enter name:")
# salary = int(input("Salary:"))
# ename2 = input("Enter name:")
# salary2 = int(input("Salary:"))
# e1 = Employee(ename,salary)
# e2 = Employee(ename2,salary2)
# e1.display()
# e2.display()
employees = []
n = int(input("How many employees: "))
for i in range(n):
    ename = input('Enter name:')
    salary = int(input('Enter salary:'))

    e1 = Employee(ename,salary)
    employees.append(e1)
for e in employees:
    e.display()