class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print('Name:',self.name)
        print('Marks:',self.marks)
def save_student(student):
    f=open('students.txt','a')
    f.write(student.name+ ' '+str(student.marks)+'\n')
    f.close()
def read_student():
    f=open('students.txt','r')
    data=f.readlines()
    for d in data:
        print(d.strip())
    f.close()
s1=Student('Nup',35)
s2=Student('Sam',40)
save_student(s1)
save_student(s2)
print('Students added ')
read_student()