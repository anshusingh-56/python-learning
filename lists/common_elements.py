l1 = [5,4,8,3,2,2,5,6]
l2 = [2,6,4,4,9,2,8,2]
l3 = []

for i in l1:
    if i in l2 and i not in l3:
        l3.append(i)

print("Common elements: ", l3)