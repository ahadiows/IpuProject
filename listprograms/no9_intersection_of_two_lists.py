l1 = [10, 20, 30, 40, 50]
l2 = [30, 40, 60, 70, 80]

intersectionset = []

for i in l1:
    if i in l2:
        intersectionset.append(i)

print(intersectionset)
