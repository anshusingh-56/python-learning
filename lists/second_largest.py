list = [50,40,90,55,70,88,46]

largest = list[0]
second = list[0]

for l in list:
    if l > largest:
        second = largest 
        largest = l
    elif l > second and l != largest:
        second = l
    
print("Second largest number is ", second)
