class Student:
    def __init__(self,marks):
        self.marks=marks
    def __add__(self, other):
        return self.marks+other.marks
    def __sub__(self, other):
        return self.marks-other.marks

s1=Student(80)
s2=Student(80)
print(s1+s2)
print(s1-s2)
# - __sub__ subtracts values.
# - __eq__ compares equality.
# - __lt__ checks less than.
# - __str__ controls the printable representation of an object.