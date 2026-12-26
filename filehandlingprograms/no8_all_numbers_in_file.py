var = open("numfile.txt", "r")
txt = var.read()
numbers = ("0","1","2","3","4","5","6","7","8","9")
answerset = set()
words = list(txt)
#print(txt)
for i in words:
	if i in numbers:
		answerset.add(i)
print(answerset)
