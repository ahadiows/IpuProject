nlist = [1, 2, -1, 23, 5, 19, 123, 23, 81, 124, 0, 89, 4]

n = nlist[0]
m = 0

for i in nlist:
    if i > n:
        m = n
        n = i


print(m)
