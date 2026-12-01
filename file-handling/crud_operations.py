
# CRUD OPERATIONS USING FILE HANDLING
# C - Create
# R - Read
# U - Update
# D - Delete

file = "Students.txt"


# 1. INSERT DATA
def insertdata():

    with open(file, "a") as f:

        roll, name, marks = input(
            "Enter roll, name and marks: "
        ).split()

        f.write(roll + " " + name + " " + marks + "\n")

    print("Record inserted!")


# 2. DISPLAY DATA
def displaydata():

    try:
        with open(file, "r") as f:
            data = f.readlines()

        for i in data:
            print(i.strip())

    except FileNotFoundError:
        print("File not found!")


# 3. SEARCH DATA
def searchdata():

    try:
        with open(file, "r") as f:
            data = f.readlines()

        found = False
        r1 = input("Enter roll to search: ")

        for i in data:
            r, n, m = i.strip().split()

            if r == r1:
                print(i.strip())
                print("Data found!")
                found = True

        if not found:
            print("Data not found!")

    except FileNotFoundError:
        print("File not found!")


# 4. UPDATE DATA
def updatedata():

    try:
        with open(file, "r") as f:
            data = f.readlines()

        found = False
        r1 = input("Enter roll to update: ")

        with open(file, "w") as f:

            for i in data:
                r, n, m = i.strip().split()

                if r == r1:
                    n1, m1 = input(
                        "Enter new name and marks: "
                    ).split()

                    f.write(r + " " + n1 + " " + m1 + "\n")
                    found = True

                else:
                    f.write(i)

        if found:
            print("Record updated!")
        else:
            print("Data not found! Cannot update!")

    except FileNotFoundError:
        print("File not found!")


# 5. DELETE DATA
def deletedata():

    try:
        with open(file, "r") as f:
            data = f.readlines()

        found = False
        r1 = input("Enter roll to delete: ")

        with open(file, "w") as f:

            for i in data:
                r, n, m = i.strip().split()

                if r == r1:
                    print("Record deleted!")
                    found = True

                else:
                    f.write(i)

        if not found:
            print("Data not found! Cannot delete!")

    except FileNotFoundError:
        print("File not found!")


# MAIN MENU
ch = 0

while ch != 6:

    print("\n----- MENU -----")
    print("1 - Insert")
    print("2 - Update")
    print("3 - Delete")
    print("4 - Search")
    print("5 - Display")
    print("6 - Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        insertdata()

    elif ch == 2:
        updatedata()

    elif ch == 3:
        deletedata()

    elif ch == 4:
        searchdata()

    elif ch == 5:
        displaydata()

    elif ch == 6:
        print("Program ended!")

    else:
        print("Invalid choice!")
