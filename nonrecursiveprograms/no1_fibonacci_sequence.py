flist = [0, 1]

inp = int(input("Enter the iteration till you wanna print a fibonacci sequence: "))

for i in range(1, inp):
    flist.append(flist[-1] + flist[-2])

print(flist)

