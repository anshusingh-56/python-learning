# READ OPERATION
# read() reads the complete file content.

with open("Data.txt", "r") as f:
    data = f.read()

    print(data)
    print("Data type:", type(data))
