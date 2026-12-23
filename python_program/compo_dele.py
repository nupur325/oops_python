#Composition
# A Car HAS an Engine. This is composition.
class Engine:      # one class
    def start(self):
        print('Engine started')
class Car:          #another class.
    def __init__(self):
        self.engine=Engine()    #creates an Engine object inside Car
    def car_start(self):
        self.engine.start()
c1=Car()
c1.car_start()

#Delegation
# one class passes a task to another class instead of doing it itself.
class Printer:
    def print_data(self):
        print('Printing document')
class Computer:
    def __init__(self):
        self.printer = Printer()
    def print_document(self):
        self.printer.print_data()
p1=Computer()
p1.print_document()