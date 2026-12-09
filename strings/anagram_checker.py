str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

sort1 = sorted(str1)
sort2 = sorted(str2)

if sort1 == sort2:
    print("Anagram")
else:
    print("Not anagram")