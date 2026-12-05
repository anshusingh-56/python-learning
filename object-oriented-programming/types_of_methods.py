# Types of Methods
# 1. Instance Method
# 2. Class Method
# 3. Static Method

class Employee:

    company = "NewData Ltd."

    def __init__(self, id, name):
        self.id = id
        self.name = name

    # Instance Method
    def display(self):
        print("Employee ID:", self.id)
        print("Employee Name:", self.name)

    # Class Method
    @classmethod
    def data(cls):
        print("Company:", cls.company)

    # Static Method
    @staticmethod
    def greet():
        print("Hello! Welcome to Employee Class")


e1 = Employee(12, "Akash")

e1.display()
Employee.data()
Employee.greet()
