l1 = [1,5,3,4,7,8,9,6]

l2 = []
l3 = []

for i in l1:
    if i % 2 == 0:
        l2.append(i)
    else:
        l3.append(i)

print("Even list: ", l2)
print("Odd list: ", l3)