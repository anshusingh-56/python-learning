# self keyword
# self refers to the current object of the class.

class Employee:

    def __init__(self):
        print("Address of self:", id(self))
        self.name = input("Enter your name: ")


obj1 = Employee()
print("Address of object 1:", id(obj1))

obj2 = Employee()
print("Address of object 2:", id(obj2))

print(obj1.name)
print(obj2.name)
