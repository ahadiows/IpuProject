l = [1,2,3,4,5,6,7,8,9,10]
l2 = []
buffer = 0
for i in l:
	buffer += i
	l2.append(buffer)
print(l2)
