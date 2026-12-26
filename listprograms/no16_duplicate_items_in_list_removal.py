l1 = [1, 2, 4, 1, 5, 8, 12, 34, 12, 81]

l2 = []

for i in l1:
    if i not in l2:
        l2.append(i)

print(l2)
