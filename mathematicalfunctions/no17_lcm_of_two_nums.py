n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))

n1divlist = []
n2divlist = []
sharedlist = []
for i in range(1, n1+1):
    if n1 % i == 0:
        n1divlist.append(i)

for i in range(1, n2+1):
    if n2 % i == 0:
        n2divlist.append(i)


print(n1divlist, n2divlist)

for num in n1divlist:
    if num in n2divlist:
        sharedlist.append(num)

gcd = max(sharedlist)

lcm = (n1*n2)/gcd

print(f"The lcm is {lcm}")
