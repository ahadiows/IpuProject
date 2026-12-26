l1 = [1, 4, -1, 23, -8923, 12]
l2 = [20, 14, 8712, -12, 0]

l1 += l2
print(l1)
#l3 = [l1[0]]
l3 = list()


for num in l1:
    for m in l3:
        if num < m:
            l3.insert((l3.index(m)), num)
            break
            #continue
    else:
        l3.append(num)
        #break
        #print(l3)

print(l3)

