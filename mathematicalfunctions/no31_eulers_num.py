n = int(input("Enter the number of n you want: "))
a = 0
for i in range(n+1):
	b = 1
	for j in range(1,i+1):
		#print(num, n)
		b *= j
	else:
		a += 1/b
print(a)
