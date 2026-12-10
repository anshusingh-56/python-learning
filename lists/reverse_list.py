l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
l2 = []

for i in range(len(l1) - 1, -1, -1):
    l2.append(l1[i])

print("Reverse list is:", l2)