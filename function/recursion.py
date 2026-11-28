# Simple Function
def hello():
    print("Hii")


hello()


# Recursion: Print 1 to 10
def num(n):
    if n == 0:
        return

    num(n - 1)
    print(n)


num(10)
print("Code end here !!!")
print()


# Recursion: Print 10 to 1
def num_reverse(n):
    if n == 0:
        return

    print(n)
    num_reverse(n - 1)


num_reverse(10)
print("Code end here !!!")


# Factorial using Recursion
def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)


number = int(input("Enter any number: "))
print("Factorial is", factorial(number))
