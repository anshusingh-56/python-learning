# Specific Exception Handling
# ZeroDivisionError occurs when a number is divided by zero.
# ValueError occurs when the input value is invalid.

try:
    a = int(input("Enter 1st number: "))
    b = int(input("Enter 2nd number: "))

    c = a / b
    print("Division is:", c)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Enter numbers only!")
