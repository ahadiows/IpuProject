# normally, only for reference here
n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))

n1divlist = []
n2divlist = []
sharedlist = []
l = 1
i = 1

def listcreation(num, i, l):
    if num % i == 0:
        l.append(i)
    i += 1
    print(l)
    if i > int(num):
        print(l)
        i = 1
    else:
        listcreation(num, i, l)

listcreation(n1, l, n1divlist)
listcreation(n2, l, n2divlist)

#for i in range(1, n1+1):
#    if n1 % i == 0:
#        n1divlist.append(i)
#
#for i in range(1, n2+1):
#    if n2 % i == 0:
#        n2divlist.append(i)
#
#
print(n1divlist, n2divlist)

for num in n1divlist:
    if num in n2divlist:
        sharedlist.append(num)
print(sharedlist, 123)
gcd = max(sharedlist)

lcm = (n1*n2)/gcd

print(f"The lcm is {lcm}")
print(f"The gcd is {gcd}")
