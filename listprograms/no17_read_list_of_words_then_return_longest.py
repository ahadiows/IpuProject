l1 = ["1", 1233, "dshaa", "123husa", "1", "ak" , "12312223", "Trues", ""]

l2 = ""

for num in l1:
	if len(str(num)) > len(l2):
		l2 = str(num)
print(l2)

