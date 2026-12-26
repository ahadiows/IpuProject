num = int(input("enter num: "))
endlist = []
remainder = 0
result = num

#while num != 0:
#	remainder = num%2
#	endlist.insert(0, remainder)
#	num = int(num/2)

def fu(num):
	remainder = num%2
	endlist.insert(0, remainder)
	num = int(num/2)
	if num != 0:
		fu(num)
	else:
		print(endlist)
fu(num)


