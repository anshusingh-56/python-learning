# Raise Keyword
# raise is used to manually generate an exception.
# Here, users below 18 years are not eligible to vote.

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError

except ValueError:
    print("Not eligible!")

else:
    print("You are eligible to vote.")
