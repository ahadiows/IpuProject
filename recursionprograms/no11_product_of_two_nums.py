a = int(input("Enter The First Number: "))
b = int(input("Enter The Second Number: "))
x = 0
i = 0
def foo(x, i, a, b):
	x += a
	i += 1
	#print(x, i, a, b)
	if i != b:
		foo(x, i, a, b)
	else:
		print(x)

foo(x, i, a, b)
#print(x)
