text = input("Enter a sentence: ")

words = text.split()
result = ""

for word in words:
    result += word[::-1] + " "

print("Reverse string: ", result)