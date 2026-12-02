# Multiple Exception Handling
# One except block can handle multiple exception types.

try:
    a = int(input("Enter 1st number: "))
    b = int(input("Enter index: "))

    arr = [10, 20, 30]

    c = arr[b] / a
    print("Division is:", c)

except (ZeroDivisionError, ValueError, IndexError):
    print("Error occurred!")
