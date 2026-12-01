# READLINE OPERATION
# readline() reads one line at a time.

with open("Data.txt", "r") as f:

    print("First line:", f.readline())
    print("Second line:", f.readline())

    data = f.readline()
    print("Third line:", data)
    print("Data type:", type(data))
