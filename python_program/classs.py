class Student:
    def __init__(self,name='unknown',age=23): #constructor with default arguments
        self.name = name
        self.age = age
    def display(self):
        print("Name: ",self.name)
        print("Age: ",self.age)
s1 = Student('Nupur',21) #parameterized constructor
s2 = Student()
s2.display()
s1.display()

class Employee:
    company = 'Tcs'     #class variable - shared by its objects
    def __init__(self,ename,salary):    #instance variable
        self.ename = ename
        self.salary = salary
    def display(self):
        print("Employee name:",self.ename)
        print("Salary:",self.salary)
        print("Company:",Employee.company)      #To change the class variable for everyone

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
for i in range(n):          #Every iteration creates a new Employee object and adds it to the list.
    ename = input('Enter name:')        # Take input
    salary = int(input('Enter salary:'))

    e1 = Employee(ename,salary)         # Create object
    employees.append(e1)                # Append object to list
for e in employees:
    e.display()

