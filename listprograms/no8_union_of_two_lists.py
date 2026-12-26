l1 = [10, 20, 30, 40, 50]
l2 = [30, 40, 60, 70, 80]

unionset = l1.copy()
for i in l2:
    if i not in unionset:
        unionset.append(i)

print(unionset)
