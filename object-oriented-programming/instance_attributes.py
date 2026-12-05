# Instance Attributes
# Instance attributes belong to individual objects.
# Each object can have different values.

class Employee:

    company = "NewData"

    def __init__(self, id, name):
        self.id = id
        self.name = name


e1 = Employee(123, "Ayush")
e2 = Employee(124, "Anshu")

print(e1.id)
print(e1.name)

print(e2.id)
print(e2.name)

# Class attribute can be accessed through class or object
print(Employee.company)
print(e1.company)
