# READLINES OPERATION
# readlines() returns all lines in a list.

with open("Data.txt", "r") as f:

    data = f.readlines()

    print(data)
    print("Data type:", type(data))

    # Print each line separately.
    for i in data:
        print(i.strip())
