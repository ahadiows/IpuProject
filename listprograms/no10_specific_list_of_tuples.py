nrange = int(input("Enter the range in which you want the list: "))
nlist = []

for i in range(1, nrange+1):
    nlist.append((i, i*i))
print(nlist)
