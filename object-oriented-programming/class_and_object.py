# Class and Object
# Class is a blueprint or template.
# Object is an instance of a class.

class Student:

    roll = 10
    name = "Not Given"
    marks = 10.10

    def display(self):
        print("Roll:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.marks)


# Creating objects
s1 = Student()
s2 = Student()

s1.display()

# Changing attributes of s2
s2.roll = 25
s2.name = "Anshu"

s2.display()
