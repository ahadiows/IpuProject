import math

def facfunc(n):
    num = 1
    for i in range(1,n+1):
        #print(num, n)
        num *= i
    else:
        return(num)

inp = int(input("Enter the value you want sin series of (in degrees): "))
n = int(input("Enter the value of n: "))
x = inp*(math.pi/180)
i = 1
j = 0
y = 0

if inp == 0:
    print(0)
    exit()

while j < n:
    #z = (x**i)/facfunc(i)
    z = (x**i)/math.factorial(i)
    i += 2
    if z != 0:
        y += z*((-1)**j)
        j += 1
print(y)
