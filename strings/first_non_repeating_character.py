str = input("Enter a string: ")

for ch in str:
    if str.count(ch) == 1:
        print("First non-repeating character:", ch)
        break