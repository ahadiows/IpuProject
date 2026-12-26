l = [1,2,3,1,2,4,5,7,1,2,5,6,234,561,35,1,3,5,67,1,2]
n = 0
num = int(input("which num: "))
for i in l:
	if i == num:
		n += 1
print(n)
