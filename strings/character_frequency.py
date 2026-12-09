str = input("Enter a string: ")

result = ""

for ch in str:
    if ch not in result:
        result += ch
        print(ch, ":", str.count(ch))
