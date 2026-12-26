l1 = ["1", 1233, "dshaa", "123husa", "Trues", ""]

l2 = []

for num in l1:
    for m in l2:
        if len(str(num)) < len(str(m)):
            l2.insert((l2.index(m)), num)
            break
            #continue
    else:
        l2.append(num)
        #break
        #print(l3)

print(l2)

