# APPEND OPERATION
# "a" mode adds new data without deleting old data.

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    data = input("Enter roll and name: ")
    students.append(data + "\n")

with open("Data.txt", "a") as f:
    f.writelines(students)

print("Data appended successfully!")
