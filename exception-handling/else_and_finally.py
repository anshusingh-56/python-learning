# Else and Finally
# else executes when no exception occurs.
# finally always executes, whether an exception occurs or not.

try:
    a = int(input("Enter 1st number: "))
    b = int(input("Enter 2nd number: "))

    c = a / b

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Enter numbers only!")

else:
    print("Division is:", c)

finally:
    print("Program ended here...")
