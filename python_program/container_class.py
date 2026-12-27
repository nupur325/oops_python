class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print('Name:',self.name)
        print('Marks:',self.marks)
class College():
    def __init__(self):
        self.students=[]    #Creates an empty list inside the College object.
    def add_student(self,student):
        self.students.append(student)   #Adds a Student object to the list.
    def show(self):
        for s in self.students:
            s.display()
s1=Student('nup',99)
s2=Student('sam',98)
c1=College()
c1.add_student(s1)
c1.add_student(s2)
c1.show()