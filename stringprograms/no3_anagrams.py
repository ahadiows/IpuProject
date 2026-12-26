a = input("Enter the first string: ")
b = input("Enter the second string: ")
a.lower()
b.lower()
alist = []
blist = []

for l in a:
    if l != " ":        
        alist.append(l)
for l in b:
    if l != " ":
        blist.append(l)

#alist = set(alist)
#blist i set(blist)

print(alist, blist)
#print(alist == blist)

for i in alist:
    if i in blist:
        blist.remove(i)
    else:
            print("not possible")
            break
else:
    print("possible")
