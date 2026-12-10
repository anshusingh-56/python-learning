numbers = [1, 2, 3, 4, 5]
k = 2

num1 = numbers[-k:]
num2 = numbers[:-k]

rotate = num1 + num2

print("Rotated list: ", rotate)