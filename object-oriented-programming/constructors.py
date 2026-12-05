# Constructor
# __init__() is automatically called when an object is created.
# It initializes the object's attributes.

class Employee:

    def __init__(self):
        print("Default constructor called")
        self.name = input("Enter employee name: ")


obj1 = Employee()
obj2 = Employee()

print(obj1.name)
print(obj2.name)


# Parameterized Constructor

class Student:

    def __init__(self, roll, name, marks):
        print("Parameterized constructor called")

        self.roll = roll
        self.name = name
        self.marks = marks

    def display(self):
        print("Roll:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.marks)


s1 = Student(12, "Akshay", 64.55)
s2 = Student(13, "Anjali", 68.22)

s1.display()
s2.display()
