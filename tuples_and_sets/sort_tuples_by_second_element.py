students = [
    ("Anshu", 85),
    ("Rahul", 72),
    ("Priya", 95),
    ("Aman", 68)
]

result = sorted(students, key=lambda x: x[1])

print("Sorted Tuples:", result)