n = int(input("Enter n"))
x = int(input("Enter x"))
a = 0
for i in range(n+1):
	a += (x**n)/n

print(a)
