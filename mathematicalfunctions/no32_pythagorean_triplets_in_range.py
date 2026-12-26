import math

num = int(input("Enter the range: "))

m = 2
#n = 1
el = []

while True:
	for n in range(1,m):
		l = []
		if math.gcd(m, n) == 1:
			a = m**2 - n**2
			b = 2*m*n
			c = m**2 + n**2
			l = [a,b,c]
			if c <= num:
				el.append(l)
			else:
				print(el)
				exit()

			for i in range(2, num):
				#print(i)
				if (l[2])*i <= num:
					#print(i)
					ll = []
					ll.append(l[0]*i)
					ll.append(l[1]*i)
					ll.append(l[2]*i)
					el.append(ll)


	m += 1
	if num < (m**2 + n**2):
		print(el)
		exit()
		
