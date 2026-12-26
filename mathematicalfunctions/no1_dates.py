def leapyear(a):
	if a%4 == 0:
		if a%100 == 0:
			if a%400 == 0:
				return True
			else:
				return False
		else:
			return True
	else:
		return False

def app(a,b,c):
	l = []
	l.append(a)
	l.append(b)
	l.append(c)
	print(l)
	exit()


d = int(input("Enter the date: "))
m = int(input("Enter the month: "))
y = int(input("Enter the year: "))

m31 = [1,3,5,7,8,10,12]
m30 = [4,6,9,11]

if m in m31:
	if d < 31:
		app(d+1,m,y)
	elif d == 31:
		if m != 12:
			app(1,m+1, y)
		else:
			app(1,1,y+1)
	else:
		print("invalid date")

elif m in m30:
	if d < 30:
		app(d+1,m,y)
	elif d == 30:
		app(1,m+1, y)
	else:
		print("invalid date")
elif m == 2:
	if leapyear(y):
		if d < 29:
			app(d+1,m,y)
		elif d == 29:
			app(1,m+1, y)
		else:
			print("invalid date")
	else: # unleapyear
		if d < 28:
			app(d+1,m,y)
		elif d == 28:
			app(1,m+1, y)
		else:
			print("invalid date")
else: # invalid month
	print("invalid date")



