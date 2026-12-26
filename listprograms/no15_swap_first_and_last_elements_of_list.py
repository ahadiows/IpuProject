l1 = [1, 2, 3, 4, 6]

print(l1)

l1.insert(0, l1[-1])
l1[-1] = l1[1]
l1.pop(1)

print(l1)
