n = int(input("Enter the number of rows you want the identity matrix to have"))

for i in range(n):
    nlist = []
    for j in range(n):
        if i == j:
            nlist.append(1)
        else:
            nlist.append(0)
    print(nlist)
