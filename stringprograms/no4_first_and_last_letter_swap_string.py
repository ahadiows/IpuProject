givenstring = "123456"

l1 = list(givenstring)

print(l1)

l1.insert(0, l1[-1])
l1[-1] = l1[1]
l1.pop(1)

finalstring = "".join(l1)

print(givenstring)
print(finalstring)
