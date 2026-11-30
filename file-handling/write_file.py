# WRITE OPERATION
# "w" mode creates a file or overwrites existing data.

with open("Data.txt", "w") as f:

    roll = input("Enter roll no: ")
    name = input("Enter name: ")

    f.write("Roll " + roll + "\n")
    f.write("Name " + name + "\n")

print("Data written successfully!")
