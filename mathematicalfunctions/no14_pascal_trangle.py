import math

n = int(input("Enter the number of rows: "))

for i in range(n):
	gl = []
	for j in range(i+1):
		#print(i,j)
		gl.append(math.comb(i, j))
	print(gl)
