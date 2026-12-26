l1 = [(1,2, 0),(31,1),(-1023, 3, 123, 2),(9, 0, 12)]

l2 = []


for num in l1:
    for m in l2:
        if num[-1] < m[-1]:
            l2.insert((l2.index(m)), num)
            break
            #continue
    else:
        l2.append(num)
        #break
        #print(l3)

print(l2)
