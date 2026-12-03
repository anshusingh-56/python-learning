# Custom Exception
# We can create our own exception class
# by inheriting the built-in Exception class.

class HumaraException(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise HumaraException("Not Eligible!")

except HumaraException as e:
    print(e)
