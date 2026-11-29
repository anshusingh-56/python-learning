import random

# Random integer
print(random.randint(1, 100))

# Random float
print(random.random())

# Random number between range
print(random.randrange(1, 10))

# Random choice
names = ["Amit", "Rahul", "Ravi", "Mohit"]
print(random.choice(names))

# Shuffle list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)

# Select multiple random elements
print(random.sample(numbers, 3))

# Random float between range
print(random.uniform(10, 50))

# Without repetition
numbers = [10, 20, 30, 40, 50]
print("Sample:", random.sample(numbers, 3))

# With repetition
print("Choices:", random.choices(numbers, k=3))

# Generate OTP
otp = random.randint(100000, 999999)
print("Your OTP is:", otp)
