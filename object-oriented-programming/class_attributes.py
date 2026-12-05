# Class Attributes
# Class attributes are shared by all objects
# unless an object overrides them.

class StudentDetails:

    name = str()
    email = str()

obj1 = StudentDetails()

obj1.name = "Anshu"
obj1.email = "anshusingh@gmail.com"

obj2 = StudentDetails()

obj2.name = "Ravi"
obj2.email = "ravisingh@gmail.com"

print(obj2.name)
print(obj1.name)
