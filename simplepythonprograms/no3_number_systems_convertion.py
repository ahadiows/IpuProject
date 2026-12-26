ch = int(input("1 for decimal to binary, 2 for binary to decimal \n3 for decimal to octa, 4 for octa to decimal, \n5 for decimal to hexadecimal, 6 for hexadecimal to decimal"))

num = input("enter num: ")
endlist = []
startlist = []
remainder = 0
div = 0

# decimal to binary/octa/hexa
def dt(num, div):
	num = int(num)
	while num != 0:
		remainder = num%div
		endlist.insert(0, remainder)
		num = int(num/div)
	print(endlist)

#b/o/h to dec
def td(num, div):
	startlist = list((str(num)))
	#print(startlist)
	startlist.reverse()
	l = len(startlist)
	cou = 0
	res = 0
	for i in startlist:
		if i == "a" or i == "A":
			i = 10
		if i == "b" or i == "B":
			i = 11
		if i == "c" or i == "C":
			i = 12
		if i == "d" or i == "D":
			i = 13
		if i == "e" or i == "E":
			i = 14
		if i == "f" or i == "F":
			i = 15
		res += (int(i))*(div**cou)
		cou += 1
	print(res)				


if ch == 1:
	dt(num, 2)
elif ch == 2:
	td(num, 2)
elif ch == 3:
	dt(num, 8)
elif ch == 4:
	td(num, 8)
elif ch == 5:
	dt(num, 16)
elif ch == 6:
	td(num, 16)

