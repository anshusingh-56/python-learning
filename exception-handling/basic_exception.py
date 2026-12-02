# Exception Handling
# Exception handling is used to handle unexpected situations
# and runtime errors in a program.

a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))

try:
    c = a / b
    print("Division is:", c)

except:
    print("Cannot divide by zero!")
