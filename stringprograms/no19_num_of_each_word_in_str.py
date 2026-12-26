a = "The quick brown fox jumps over the lazy dog but the dog does not jump over the fox"


x = a.split()
#print(x)
d = {}

for i in x:
	if i in d:
		d[i] += 1
	else:
		d[i] = 1
print(d)
