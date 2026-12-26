l = [1,23,12,98,2,31,987,123,31,87]

for k in range(len(l)):
	for i in range(len(l)-k):
		if i+1 in range(len(l)): 
			if l[i] > l[i+1]:
				l[i+1] += l[i]
				l[i] = l[i+1]-l[i]
				l[i+1] -= l[i]

print(l[-2], "is the second largest number")
